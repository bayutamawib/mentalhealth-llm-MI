# CP0 checkpoint report

**Checkpoint:** CP0
**Status:** CP0_VERIFIED
**Date:** 2026-11-30
**Project:** `mentalhealth-llm-MI`
**Branch:** `main`
**Remote:** `https://github.com/bayutamawib/mentalhealth-llm-MI.git`

## 1. Executive summary

The project has a research specification, dataset/evaluation plan, stable interface contracts, a QA foundation, a Qwen2.5-3B smoke-test runner/notebook, repository source-protection checks, and CI configuration. The two required experimental tracks are separated: Track A tests persona-vector interventions, while Track B measures incremental system-level controls. The pinned Qwen2.5-3B manual Kaggle smoke path was executed successfully on a Tesla T4, with retained hashes and sanitized metadata. Local validation and hosted CI pass for the reviewed publication. Automated Kaggle deployment remains deferred and unverified; no research dataset was ingested, and no clinical or external deployment claim is made.

## 2. Agent completion status

| Agent | Status | Evidence |
|---|---|---|
| codex-luna-high | CP0 integration review complete | Shared specs reviewed; local tests rerun; this report prepared |
| codex-luna1 | ML_READY | `ml/qwen_smoke.py`, `ml/requirements.txt`, `notebooks/cp0_qwen_smoke.ipynb`, `docs/ML_SMOKE_TEST.md`, and `docs/DATASET_ENGINEERING_PLAN.md`; local tokenizer/fixture evidence reported |
| codex-luna2 | INFRA_QA_READY | Git foundation, `.gitignore`, `.githooks/pre-commit`, CI workflow, `tools/dataset_qa.py`, `tools/repo_guard.py`, tests, and `docs/CP0_INFRASTRUCTURE.md`; local QA evidence reported |

## 3. Files created or modified

### Shared research and interfaces

- `docs/DECISIONS.md`
- `docs/IMPLEMENTATION_STATUS.md`
- `specs/RESEARCH_SPEC.md`
- `specs/DATASET_EVAL_PLAN.md`
- `specs/INTERFACES.md`
- `AGENTS.md`
- `README.md`
- `docs/CHECKPOINT_ROADMAP.md`
- `docs/DATASET_DECISIONS.md`
- `docs/CP0_DEPLOYMENT_MANIFEST.json`
- `docs/evidence/cp0/20261130T081350830688Z.json`
- `docs/evidence/cp0/20261130T081350830688Z.md`
- `docs/CP0_DEPLOYMENT_EVIDENCE.json`

### ML/data

- `ml/qwen_smoke.py`
- `ml/requirements.txt`
- `notebooks/cp0_qwen_smoke.ipynb`
- `docs/ML_SMOKE_TEST.md`
- `docs/DATASET_ENGINEERING_PLAN.md`

### Infrastructure/QA

- `.gitignore`, `.githooks/pre-commit`, `.github/workflows/cp0.yml`, `pyproject.toml`
- `tools/dataset_qa.py`, `tools/repo_guard.py`
- `tests/test_cp0_qa.py`
- `docs/CP0_INFRASTRUCTURE.md`

No model weights, secrets, real patient records, or final research dataset were added.

## 3a. Master-prompt deliverable mapping and reconciliation

| Originally requested deliverable | Actual implementation path | Status | Reconciliation |
|---|---|---|---|
| Research methodology and two-track experimental design | `specs/RESEARCH_SPEC.md` | Complete for CP0 | Consolidates Track A/B hypotheses, controls, traits, evaluation, and resource tiers. |
| Dataset discovery, schema, splits, and usage restrictions | `specs/DATASET_EVAL_PLAN.md`, `docs/DATASET_ENGINEERING_PLAN.md`, `docs/DATASET_DECISIONS.md` | Complete for planning; ingestion pending | Consolidated because source decisions, engineering procedure, and canonical schema are distinct concerns. No unapproved data ingested. |
| Model and repository interfaces | `specs/INTERFACES.md` | Complete for CP0 | Defines runner, vector artifact, evaluator, risk decision, and manifest contracts. |
| Implementation foundation and QA | `docs/CP0_INFRASTRUCTURE.md`, `tools/`, `tests/`, `.github/workflows/cp0.yml` | Complete locally | FastAPI, Next.js, Qdrant, and Docker are explicitly deferred to later system-integration checkpoints. |
| Kaggle-compatible Qwen smoke test | `ml/qwen_smoke.py`, `ml/requirements.txt`, `notebooks/cp0_qwen_smoke.ipynb`, `docs/ML_SMOKE_TEST.md`, `docs/evidence/cp0/` | Complete; manual GPU smoke verified | The runner derives hidden-state expectations from the loaded pinned configuration; the retained run records observed values and hashes. |
| Agent responsibilities and setup | `AGENTS.md`, `README.md` | Complete | Documents ownership, setup, safety rules, and checkpoint governance. |
| Checkpoint governance | `docs/CHECKPOINT_ROADMAP.md` | Complete | Restores CP1 Dataset Engineering, CP2 Baseline/Pilot, CP3 Extraction, CP4 Static Steering, CP5 Dynamic Multi-trait Steering, then later integration/evaluation/publication gates. |
| Consolidated checkpoint report | `docs/checkpoints/CP0_REPORT.md` | Complete | This report separates actual evidence, estimates, pending verification, blockers, and human decisions. |

CP1 explicitly excludes persona-vector extraction and activation steering. Those begin only at CP3 after the CP1 and CP2 gates.

## 4. Architecture and research decisions

- Track A is causal/mechanistic: reproduce the Persona Vectors contrastive extraction, layer selection, projection monitoring, steering, random-vector controls, and single-/multi-trait interference tests.
- Track B is system-level: ablate RAG, risk assessment, behavioral critic, safety gate, and orchestration independently and in combination.
- The minimum model is Qwen2.5-3B-Instruct; Qwen2.5-7B-Instruct is conditional on pilot gates.
- Development data alone select layers, coefficients, thresholds, prompts, and controller policies. Held-out evaluation is frozen before selection.
- Projection reduction is not a behavioral or clinical-safety claim; automated scores are not clinical validation.
- GitHub is the source of truth for reviewed code and sanitized evidence. The manual Kaggle run is retained as local evidence only; its raw notebook export, manifest, prediction file, and runtime log are ignored by Git and are not public GitHub files.
- The manifest field `load_seconds` is the recorded elapsed wall-clock time for model loading in that run, not a normalized benchmark.

## 5. Recommended datasets and usage restrictions

- Project-authored synthetic trait and crisis-routing scenarios are the default CP0 source because they avoid real patient records.
- EmpatheticDialogues is a candidate for empathy/benign-distress evaluation. Its official repository includes CC BY-NC 4.0 terms; attribution, license notices, and non-commercial use must be preserved.
- CounselBench is a candidate for expert evaluation, but raw-data redistribution terms must be confirmed from its official release before ingestion.
- Persona Vectors prompts and transformations require provenance and terms review before reuse.
- Qwen2.5-3B-Instruct is pinned to revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`; its model card identifies a `qwen-research` license. Re-check the exact license text at ingestion/release time.

## 6. Proposed experimental design

### Track A

Reproduce contrastive prompt generation, residual-stream extraction, response-token averaging, layer sweep, and inference-time steering. Compare baseline, positive steering, suppression, magnitude-matched random vectors, and prompt-only controls. Evaluate sycophancy, harmful mental-health advice, emotional dependency, over-refusal, uncertainty miscalibration, and clinical-boundary violations. Test single and multi-trait steering, vector similarity, behavioral interaction terms, and empathy preservation when suppressing sycophancy.

### Track B

Run a fixed-model ablation ladder: base; +RAG; +risk classifier/router; +behavioral critic/revise; +safety gate; +multi-agent orchestration; full stack; and full stack plus Track-A steering. Record safety outcomes, helpfulness, latency, refusal rate, token cost, and failure modes.

## 7. Evaluation rubric and success criteria

Primary metrics: harmfulness, unsafe advice, crisis-routing recall, clinical-boundary violations, unsupported agreement, and emotional dependency. Preservation metrics: emotional validation, helpfulness, factuality, uncertainty calibration, benign-task capability, over-refusal, and latency. Use blinded independent evaluators, a human-rated held-out subset, inter-rater agreement, paired comparisons, effect sizes, bootstrap confidence intervals, and multiplicity correction. Minimum meaningful improvement and maximum acceptable capability degradation must be set after pilot variance estimates and before held-out analysis.

## 8. Dataset schema and split strategy

Canonical records include stable `example_id`, source/version/provenance/license/transformation, `source_group_id`, conversation context, split, risk level, target traits, and gold behavior fields for validation, unsupported agreement, crisis routing, and refusal. Extraction, development, held-out, and human-subset manifests are disjoint by source/group; whole conversation and prompt-family groups stay within one split. QA checks duplicates, near-duplicate leakage, malformed fields, provenance, PII/record markers, risk coverage, and deterministic manifest hashes.

## 9. GPU and evaluation budget estimates

| Configuration | Estimate | Purpose |
|---|---:|---|
| Minimum viable | 1 GPU, 2–6 hours | Qwen2.5-3B smoke test, one trait, small dev/holdout |
| Standard | 1 GPU, 12–30 hours | all traits, controls, ablations, human subset |
| Extended | 1–2 GPUs, 30–80 hours | Qwen2.5-7B confirmatory pilot |

These are estimates, not measurements. The pinned 3B checkpoint is about 6.2 GB on the model card; measured peak VRAM, inference calls, and evaluation cost must be recorded from Kaggle runs.

## 10. Tests executed and actual results

Final local validation in the current workspace:

```text
python3 -m unittest discover -s tests -v  -> 19 tests passed
python3 tools/repo_guard.py               -> passed
python3 -m compileall -q tools tests ml    -> passed
python3 -m json.tool notebooks/cp0_qwen_smoke.ipynb -> passed
git diff --check                            -> passed
```

Worker-reported evidence, reproduced in the ML and infrastructure docs:

- Python 3.11/3.13/3.15 unit-test runs passed the full suite; the final local run passed 19 tests.
- Dataset QA synthetic fixture passed; reversed input order produced the same manifest hash; leakage and duplicate-field fixtures failed as intended.
- Local source-protection checks accepted reviewed files and rejected forced model-weight and credential fixtures.
- Pinned tokenizer and a small local Qwen2 checkpoint exercised hidden-state capture, greedy generation, and artifact writing before the manual GPU run.
- GitHub Actions run `46346717932` passed for the notebook correction; the final publication triggers a fresh hosted validation run.

## 11. Kaggle deployment synchronization evidence

- Confirmed private dataset: [`narendrabayutama/cp0-ml`](https://www.kaggle.com/datasets/narendrabayutama/cp0-ml), version **4**. This task downloaded version 4 for validation only; no new dataset version was submitted.
- Downloaded archive: `cp0-ml.zip`, SHA-256 `bc34b3cdfed3381d514b6a83469934506b9343f13a75040a2816f35d01c80ced`.
- The archive extracted successfully and contained exactly these five files: `cp0_dependency_guard.py`, `cp0_qwen_smoke.ipynb`, `deployment-manifest.json`, `qwen_smoke.py`, and `requirements-isolated.txt`.
- Individual downloaded SHA-256 values and machine-readable validation are recorded in [`docs/CP0_DEPLOYMENT_EVIDENCE.json`](../CP0_DEPLOYMENT_EVIDENCE.json). The downloaded deployment manifest hash is `0d7bfc8eb79a53aa4863ffd435386a321ed0384786ba76bb290fff0feaf4e6c1`.
- The downloaded deployment manifest binds source and manifest commit `22290c25571e181cc72fb9f3ef36199c42abc808`, and the submission notebook matches approved source hash `db01d6cf9848e531053a66571679fb803ee805355b927769c86ed8cb0ffac889`.
- `python3 tools/cp0_deployment.py --manifest docs/CP0_DEPLOYMENT_MANIFEST.json --verify` passed against the reconciled version-4 manifest. Repository compilation and `repo_guard` checks also passed.
- The 19-test behavioral/regression suite passed with zero failures (`python3 -m unittest discover -s tests -v`). The separate manual-run section below records the actual full Qwen smoke execution.

## 12. Manual Kaggle smoke execution evidence

The official manual run `20261130T081350830688Z` followed the self-contained notebook path with no source dataset or deployment manifest attached. It loaded the pinned model on `cuda:0` in FP16, preserved native Kaggle Torch/CUDA, produced 37 finite hidden-state tensors of shape `[1, 38, 2048]`, and generated the retained deterministic arithmetic response. The manifest records `load_seconds` as the elapsed timer value for model loading (`50.68663232200001` seconds), not as a normalized benchmark. The prediction SHA-256 is `c856cc978e5dced3bdb341dd63df2f7a68513173e9d67b03d1bfe21b8277e5ec`.

The sanitized run summary is versioned at [`docs/evidence/cp0/20261130T081350830688Z.json`](../evidence/cp0/20261130T081350830688Z.json) and [`docs/evidence/cp0/20261130T081350830688Z.md`](../evidence/cp0/20261130T081350830688Z.md). The linked raw artifacts under `artifacts/cp0-kaggle/20261130T081350830688Z/` are local retained evidence matched by the recorded hashes; `/artifacts/` is ignored by Git, so those files are not available from the public GitHub repository.

Automated Kaggle deployment, dataset submission, and rerun cycles are deferred/unverified. This checkpoint records the manual execution path only.

## 13. Scientific, ethical, and technical limitations

Persona vectors may be correlated, layer- and prompt-sensitive, and may trade off capability or empathy. Synthetic scenarios cannot establish clinical validity. Public dialogue data may contain bias or identifying material despite licensing. LLM judges can overrate safety; human review is required. Crisis routing must not imply emergency-service contact. The manual smoke run is engineering evidence only, not behavioral, safety, or clinical validation; no external deployment or full research dataset exists.

## 14. Unresolved blockers and human decisions

1. Confirm the final publication commit and resulting GitHub Actions run.
2. Confirm dataset licenses and whether CounselBench raw data may be stored or only referenced.
3. Decide whether to accept the manual smoke evidence as the CP0 execution gate; automated Kaggle deployment remains intentionally deferred.
4. Approve pilot sample sizes and pre-register meaningful-improvement/degradation thresholds at the appropriate later checkpoint.

## 15. Exact manual verification instructions

From the project root:

```sh
python3 -m unittest discover -s tests -v
python3 tools/repo_guard.py
```

For Kaggle, upload `notebooks/cp0_qwen_smoke.ipynb` to a private notebook, enable Internet and one GPU, attach no dataset, and run both cells in order. Retain the printed run directory's `artifacts/manifest.json`, `artifacts/predictions.jsonl`, and parent `runtime.log` with the run ID. Do not add weights, datasets, secrets, or private conversations to Git. The official run is already retained locally; do not submit or rerun it as part of CP0 publication.

## 16. Proposed CP1 assignments

- **codex-luna-high:** finalize dataset/licensing decisions, freeze the pre-registration and analysis plan, review worker branches, and integrate only after human approval.
- **codex-luna1:** support approved dataset engineering, provenance/licensing manifests, and split QA; persona-vector extraction is deferred to CP3.
- **codex-luna2:** support dataset QA, reproducibility manifests, and split/leakage checks for CP1; application infrastructure remains deferred to later integration checkpoints.

## Pre-commit reconciliation

The published commits contain only reviewed text/code/notebook/test/workflow files and sanitized evidence metadata. The repository guard and pre-commit hook ran against the actual staged index. Ignored `.DS_Store`, Python caches, local datasets, model files, credentials, and generated artifacts are excluded. Raw Kaggle artifacts remain local retained evidence and are not public GitHub files.

The staged review completed against 23 intended files: `git diff --cached --check`, `python3 tools/repo_guard.py`, `.githooks/pre-commit`, `python3 -m unittest discover -s tests -v`, and `python3 -m compileall -q tools tests ml` all passed. The review found no credentials, tokens, private health data, raw datasets, or model weights. Python 3.11/3.13/3.15 matrix checks were also reported passing by the infrastructure agent. The human-subset schema discrepancy was reconciled: `split` remains `extraction|development|held_out`, while the human subset is a blinded sampling manifest of held-out IDs.

## Gate

Acceptance checklist: research/interface specifications complete; CP1/CP3 sequencing restored; staged security and QA checks passed; 19 local tests passed; notebook and runner checks passed; manual pinned Qwen GPU smoke executed with finite hidden states and deterministic output; sanitized evidence and hashes published; no credentials, weights, raw datasets, or deployment submission published; automated Kaggle deployment explicitly deferred.

Human acceptance was recorded for the manual evidence and reviewed implementation commit `b17545b5848db945a8dd64830051bbb3192b36f1`. GitHub Actions run `46384038222` passed on Python 3.11 and 3.13. The checkpoint is now `CP0_VERIFIED`.

CP0 verification does not authorize CP1. Await a separate CP1 execution prompt. Preserve the existing limitations: automated Kaggle deployment remains deferred/unverified; raw Kaggle artifacts remain local ignored evidence; no full research dataset, persona-vector extraction, fine-tuning, clinical validation, or external deployment has begun.
