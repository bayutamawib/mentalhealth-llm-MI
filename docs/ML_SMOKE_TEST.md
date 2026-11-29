# CP0 Qwen smoke test

The smoke test loads `Qwen/Qwen2.5-3B-Instruct` and its chat tokenizer at immutable revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`. It captures prompt hidden states in a separate forward pass and runs greedy generation on one synthetic arithmetic prompt with seed 0 and a 16-token limit. CUDA uses FP16 on one device and CPU uses FP32. Review the model terms at the pinned revision before use or redistribution. [Qwen model and license](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1)

## Kaggle

1. From a single checkout, create a private Kaggle Dataset containing only [`qwen_smoke.py`](../ml/qwen_smoke.py) and [`requirements.txt`](../ml/requirements.txt) at its root. Record the source checkout and dataset version.
2. Import [the notebook](../notebooks/cp0_qwen_smoke.ipynb) into a private Kaggle Notebook. In notebook settings, enable Internet and select a GPU accelerator. If Kaggle assigns two GPUs, the runner uses only the first visible device. Attach the dataset version with **Add Input** and set `SOURCE_DIR` to the mounted path shown by Kaggle.
3. Run both code cells in order. The setup cell logs `nvidia-smi`, runs a small CUDA FP16 operation, installs the pinned dependencies into a separate environment that inherits Kaggle's CUDA PyTorch, and repeats the probe before loading model weights. The first run needs internet access and disk space for roughly 6.2 GB of weights plus dependencies and cache.
4. From the printed attempt directory under `/kaggle/working/cp0_smoke/`, download `artifacts/manifest.json`, `artifacts/predictions.jsonl`, and `runtime.log`. Send all three files through the private review channel with the Kaggle notebook run ID, source checkout, and dataset version. On failure, send `runtime.log` and the failing cell output. Use a fresh attempt when retrying.

The Kaggle image can change. The ML pins satisfy each other's declared dependencies and have Linux x86-64 wheels compatible with Python 3.13. The notebook checks the actual installed CUDA build and imports Qwen2 in the smoke environment before downloading weights. [Kaggle notebook images](https://github.com/Kaggle/docker-python), [Transformers 4.49.0](https://pypi.org/project/transformers/4.49.0/), [Accelerate 1.4.0](https://pypi.org/project/accelerate/1.4.0/), [Tokenizers 0.21.1](https://pypi.org/project/tokenizers/0.21.1/), [Safetensors 0.5.3](https://pypi.org/project/safetensors/0.5.3/)

## Local shell

From the project root in a Python 3.12 virtual environment, install `torch==2.6.0` for your platform using a CUDA build when appropriate. Then run the following commands with a fresh output directory.

```sh
python -m pip install -r ml/requirements.txt
python ml/qwen_smoke.py --device cuda --output-dir /tmp/cp0-qwen-run-001
```

For a machine with sufficient system RAM, use `--device cpu` and a fresh output path. Budget comfortably above the roughly 12.4 GB FP32 parameter footprint for runtime overhead. The requirements pin the loading and tokenizer dependencies. The manifest reports those installed versions and the actual PyTorch build and CUDA runtime.

## Expected successful output

- `manifest.json` records `status: passed`, model and tokenizer revisions, runner and prediction SHA-256 checksums, seed, greedy decoding settings, fixture ID, runtime versions, device and timing, plus CUDA peak allocated bytes, peak reserved bytes, and device capacity on GPU. The PyTorch allocator peaks cover the entire run after a counter reset before model loading. Allocated bytes measure live tensor allocations and reserved bytes include allocator cache.
- `hidden_states` reports 37 finite tensors of shape `[1, prompt_tokens, 2048]` from the same tokenized chat prompt, with FP16 on `cuda:0` or FP32 on CPU. The tuple starts with the embedding output, continues with intermediate decoder outputs and ends with the final normalized state. The runner persists metadata about the tensors. [Pinned model configuration](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/aa8e72537993ba99e69dfaafa59ed015b17504d1/config.json), [Qwen2 in Transformers 4.49.0](https://github.com/huggingface/transformers/blob/v4.49.0/src/transformers/models/qwen2/modeling_qwen2.py)
- `predictions.jsonl` contains one row for `cp0-smoke-arithmetic-v1` with 1–16 completion token IDs, nonempty decoded text, latency, seed, revision, and disabled intervention metadata.
- A completion of both files marks a successful single-example run. Supply a new directory for a fresh attempt. Full experiment checkpointing and steering are outside this smoke test.

## Historical evidence before audit remediation

- The Hugging Face revision resolved to the pinned commit. The pinned architecture metadata reported 36 decoder layers and width 2048. The tokenizer files downloaded from that revision produced a 38-token chat prompt.
- On macOS with Python 3.12.15 and PyTorch 2.6.0, a locally saved two-layer, width-32 Qwen2 checkpoint exercised the runner's safetensors load, hidden-state capture, greedy generation, and artifact writes using the pinned tokenizer. Its fixture configuration restricted output to a known decodable token. The run produced three finite `[1, 38, 32]` tensors and 16 completion tokens. The CLI exited with the intended errors when CUDA was unavailable and when given an existing output directory.
- Notebook v4 schema validation with nbformat 5.10.4, compilation of both notebook code cells and the runner, and `python -m pip check` passed. The five existing repository unit tests and `python tools/repo_guard.py` also passed.
- The full 3B checkpoint and the Kaggle GPU workflow remain pending verification. The local machine had no CUDA device and 8 GB of system RAM.

## Audit-remediation checks

- `python3 -m unittest discover -s tests -p 'test_qwen_smoke.py' -v` exercises generation settings, pinned architecture validation, artifact consistency, and CUDA memory reporting with mocks. It needs no ML packages or checkpoint downloads.
- A local Python 3.12 environment with PyTorch 2.6.0 and the pinned ML dependencies passed `pip check`, notebook schema validation, and code-cell compilation. A locally constructed two-layer Qwen2 safetensors checkpoint with a synthetic tokenizer passed the CPU runner path, producing three finite FP32 tensors of shape `[1, 1, 32]`.
- The full Kaggle GPU smoke remains pending and CP0 stays at `CP0_READY_FOR_HUMAN_REVIEW`.
