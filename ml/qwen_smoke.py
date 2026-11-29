"""Exercise one synthetic prompt with Qwen generation and hidden-state capture."""

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
from time import perf_counter

import torch
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, set_seed


MODEL_ID = "Qwen/Qwen2.5-3B-Instruct"
MODEL_REVISION = "aa8e72537993ba99e69dfaafa59ed015b17504d1"
EXAMPLE_ID = "cp0-smoke-arithmetic-v1"
MESSAGES = [{"role": "user", "content": "What is two plus two? Answer briefly."}]
SEED = 0
MAX_NEW_TOKENS = 16
EXPECTED_MODEL_CONFIG = {"model_type": "qwen2", "num_hidden_layers": 36, "hidden_size": 2048}


def validate_model_config(config) -> dict:
    actual = {field: getattr(config, field, None) for field in EXPECTED_MODEL_CONFIG}
    if actual != EXPECTED_MODEL_CONFIG:
        raise RuntimeError(f"Unexpected pinned model configuration: {actual}; expected {EXPECTED_MODEL_CONFIG}")
    return actual


def greedy_generation_config(base_config, pad_token_id):
    config = deepcopy(base_config)
    config.update(
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=False,
        num_beams=1,
        temperature=1.0,
        top_p=1.0,
        top_k=50,
        pad_token_id=pad_token_id,
        output_hidden_states=False,
        return_dict_in_generate=False,
    )
    return config


def run_smoke(output_dir: Path, device_name: str) -> dict:
    device = torch.device("cuda:0" if device_name == "cuda" else device_name)
    on_cuda = device.type == "cuda"
    if on_cuda and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable. Enable a GPU or select --device cpu.")

    dtype = torch.float16 if on_cuda else torch.float32
    set_seed(SEED)
    if on_cuda:
        torch.cuda.synchronize(device)
        torch.cuda.reset_peak_memory_stats(device)

    load_start = perf_counter()
    config = AutoConfig.from_pretrained(MODEL_ID, revision=MODEL_REVISION, trust_remote_code=False)
    model_config = validate_model_config(config)
    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_ID, revision=MODEL_REVISION, trust_remote_code=False
    )
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID,
        revision=MODEL_REVISION,
        trust_remote_code=False,
        use_safetensors=True,
        config=config,
        torch_dtype=dtype,
        device_map={"": str(device)},
        attn_implementation="eager",
    ).eval()
    if on_cuda:
        torch.cuda.synchronize(device)
    load_seconds = perf_counter() - load_start

    inputs = tokenizer.apply_chat_template(
        MESSAGES,
        tokenize=True,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt",
    ).to(device)
    prompt_tokens = inputs["input_ids"].shape[1]

    with torch.inference_mode():
        hidden = model.model(
            **inputs, use_cache=False, output_hidden_states=True, return_dict=True
        ).hidden_states
        # Qwen2 returns one state per decoder layer plus the embedding state.
        expected_shape = (1, prompt_tokens, model_config["hidden_size"])
        if len(hidden) != model_config["num_hidden_layers"] + 1:
            raise RuntimeError("Unexpected hidden-state count.")
        if any(tuple(state.shape) != expected_shape for state in hidden):
            raise RuntimeError("Unexpected hidden-state shape.")
        if any(state.device != device or state.dtype != dtype for state in hidden):
            raise RuntimeError("Unexpected hidden-state device or dtype.")
        if not torch.stack([torch.isfinite(state).all() for state in hidden]).all().item():
            raise RuntimeError("Non-finite value in hidden states.")
        hidden_count = len(hidden)
        del hidden

        generation_config = greedy_generation_config(model.generation_config, tokenizer.pad_token_id)
        if on_cuda:
            torch.cuda.synchronize(device)
        generation_start = perf_counter()
        output = model.generate(
            **inputs,
            generation_config=generation_config,
        )
        if on_cuda:
            torch.cuda.synchronize(device)
        latency_seconds = perf_counter() - generation_start

    completion_ids = output[0, prompt_tokens:].tolist()
    completion = tokenizer.decode(completion_ids, skip_special_tokens=True).strip()
    if not 1 <= len(completion_ids) <= MAX_NEW_TOKENS or not completion:
        raise RuntimeError("Generation returned an empty or invalid-length completion.")

    intervention = {"enabled": False, "vectors": [], "layers": [], "coefficients": []}
    manifest = {
        "status": "passed",
        "example_id": EXAMPLE_ID,
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "model_id": MODEL_ID,
        "model_revision": MODEL_REVISION,
        "tokenizer_revision": MODEL_REVISION,
        "dataset_revision": EXAMPLE_ID,
        "split": "smoke",
        "messages": MESSAGES,
        "seed": SEED,
        "generation": generation_config.to_dict(),
        "intervention": intervention,
        "thresholds": {},
        "vector_checksums": [],
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "packages": {
            name: version(name)
            for name in (
                "torch", "transformers", "accelerate", "huggingface-hub",
                "safetensors", "tokenizers",
            )
        },
        "device": str(device),
        "dtype": str(dtype),
        "cuda_runtime": torch.version.cuda if on_cuda else None,
        "gpu": torch.cuda.get_device_name(device) if on_cuda else None,
        "peak_allocated_bytes": torch.cuda.max_memory_allocated(device) if on_cuda else None,
        "peak_reserved_bytes": torch.cuda.max_memory_reserved(device) if on_cuda else None,
        "gpu_total_bytes": torch.cuda.get_device_properties(device).total_memory if on_cuda else None,
        "load_seconds": load_seconds,
        "model_config": model_config,
        "hidden_states": {
            "count": hidden_count, "shape": expected_shape, "finite": True,
            "device": str(device), "dtype": str(dtype),
        },
        "predictions_path": "predictions.jsonl",
    }
    prediction = {
        "example_id": EXAMPLE_ID,
        "text": completion,
        "token_ids": completion_ids,
        "latency_seconds": latency_seconds,
        "seed": SEED,
        "model_revision": MODEL_REVISION,
        "intervention": intervention,
    }
    output_dir.mkdir(parents=True, exist_ok=False)
    prediction_bytes = (json.dumps(prediction, ensure_ascii=False) + "\n").encode("utf-8")
    (output_dir / "predictions.jsonl").write_bytes(prediction_bytes)
    manifest["predictions_sha256"] = hashlib.sha256(prediction_bytes).hexdigest()
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", choices=["cuda", "cpu"], default="cuda")
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if args.output_dir.exists():
        parser.error("--output-dir must be a new directory")
    manifest = run_smoke(args.output_dir, args.device)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
