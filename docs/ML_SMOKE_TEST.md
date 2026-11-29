# CP0 Qwen smoke test

The smoke test loads `Qwen/Qwen2.5-3B-Instruct` and its chat tokenizer at immutable revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`. It captures prompt hidden states in a separate forward pass and runs greedy generation on one synthetic arithmetic prompt with seed 0 and a 16-token limit. CUDA uses FP16 on one device and CPU uses FP32. Review the model terms at the pinned revision before use or redistribution. [Qwen model and license](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1)

## Kaggle

1. Import [the notebook](../notebooks/cp0_qwen_smoke.ipynb), enable a GPU accelerator and internet access, and attach a private Kaggle Dataset containing the exact [runner](../ml/qwen_smoke.py) and [requirements](../ml/requirements.txt) at its root.
2. Set `SOURCE_DIR` to the mounted directory containing both files. Run both code cells. The install and runner use the notebook's Python in fresh subprocesses and retain Kaggle's preinstalled CUDA PyTorch build. Use a fresh session if the package installation reports conflicts that affect these dependencies.
3. Save the notebook output and download the completed run directory under `/kaggle/working/cp0_smoke/`. The first run requires internet access for roughly 6.2 GB of model weights and additional space for dependencies and cache. Select a single GPU with room for FP16 weights and inference allocations. Record measured peak allocated memory and latency from the manifest and prediction.

## Local shell

From the project root in a Python 3.12 virtual environment, install `torch==2.6.0` for your platform using a CUDA build when appropriate. Then run the following commands with a fresh output directory.

```sh
python -m pip install -r ml/requirements.txt
python ml/qwen_smoke.py --device cuda --output-dir /tmp/cp0-qwen-run-001
```

For a machine with sufficient system RAM, use `--device cpu` and a fresh output path. Budget comfortably above the roughly 12.4 GB FP32 parameter footprint for runtime overhead. The requirements pin the loading and tokenizer dependencies. The manifest reports those installed versions and the actual PyTorch build and CUDA runtime.

## Expected successful output

- `manifest.json` records `status: passed`, model and tokenizer revisions, source SHA-256, seed, greedy decoding settings, fixture ID, runtime versions, device and timing, plus CUDA peak allocated bytes on GPU.
- `hidden_states` reports 37 finite tensors of shape `[1, prompt_tokens, 2048]` from the same tokenized chat prompt. The tuple starts with the embedding output, continues with intermediate decoder outputs and ends with the final normalized state. The runner persists shape metadata only.
- `predictions.jsonl` contains one row for `cp0-smoke-arithmetic-v1` with 1–16 completion token IDs, nonempty decoded text, latency, seed, revision, and disabled intervention metadata.
- A completion of both files marks a successful single-example run. Supply a new directory for a fresh attempt. Full experiment checkpointing and steering are outside this smoke test.

## Local execution evidence

- The Hugging Face revision resolved to the pinned commit. The pinned architecture metadata reported 36 decoder layers and width 2048. The tokenizer files downloaded from that revision produced a 38-token chat prompt.
- On macOS with Python 3.12.15 and PyTorch 2.6.0, a locally saved two-layer, width-32 Qwen2 checkpoint exercised the runner's safetensors load, hidden-state capture, greedy generation, and artifact writes using the pinned tokenizer. Its fixture configuration restricted output to a known decodable token. The run produced three finite `[1, 38, 32]` tensors and 16 completion tokens. The CLI exited with the intended errors when CUDA was unavailable and when given an existing output directory.
- Notebook v4 schema validation with nbformat 5.10.4, compilation of both notebook code cells and the runner, and `python -m pip check` passed. The five existing repository unit tests and `python tools/repo_guard.py` also passed.
- The full 3B checkpoint and the Kaggle GPU workflow remain pending verification. The local machine had no CUDA device and 8 GB of system RAM.
