# CP0 checkpoint report

**Checkpoint:** CP0
**Status:** CP0_READY_FOR_HUMAN_REVIEW
**Date:** 2026-11-29
**Project:** `mentalhealth-llm-MI`
**Branch:** `main` (no commits yet)
**Remote:** `https://github.com/bayutamawib/mentalhealth-llm-MI.git` (configured locally; no push performed)

## 1. Executive summary

The project now has a research specification, dataset/evaluation plan, stable interface contracts, a CPU-only QA foundation, a Qwen2.5-3B smoke-test runner/notebook, repository source-protection checks, and CI configuration. The two required experimental tracks are separated: Track A tests persona-vector interventions, while Track B measures incremental system-level controls. Local synthetic-fixture validation passes, and the latest pre-evidence HEAD passed GitHub Actions run `46340900791`. The full Qwen2.5-3B download/inference path on Kaggle, real dataset ingestion, and any clinical or external deployment validation remain pending.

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
| Kaggle-compatible Qwen smoke test | `ml/qwen_smoke.py`, `ml/requirements.txt`, `notebooks/cp0_qwen_smoke.ipynb`, `docs/ML_SMOKE_TEST.md` | Complete as a reproducible artifact; GPU run pending | The runner derives hidden-state expectations from the loaded pinned configuration and records observed values. |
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
- GitHub is the intended source of truth. Human authorization is now recorded; commit/push remains gated on the staged security and QA checks below.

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

Primary-agent rerun in the current workspace:

```text
python3 -m unittest discover -s tests -v  -> 18 tests passed
python3 tools/repo_guard.py               -> exit 0 on current (not-yet-committed) index state
python3 -m compileall -q tools tests ml    -> passed
```

Worker-reported evidence, reproduced in the ML and infrastructure docs:

- Python 3.11/3.13/3.15 unit-test runs passed the full 18-test suite.
- Dataset QA synthetic fixture passed; reversed input order produced the same manifest hash; leakage and duplicate-field fixtures failed as intended.
- Local source-protection checks accepted reviewed files and rejected forced model-weight and credential fixtures.
- Pinned tokenizer and a small local Qwen2 checkpoint exercised hidden-state capture, greedy generation, and artifact writing. This is not a full 3B GPU run.

## 11. Kaggle deployment synchronization evidence

- Confirmed private dataset: [`narendrabayutama/cp0-ml`](https://www.kaggle.com/datasets/narendrabayutama/cp0-ml), version **4**. This task downloaded version 4 for validation only; no new dataset version was submitted.
- Downloaded archive: `cp0-ml.zip`, SHA-256 `bc34b3cdfed3381d514b6a83469934506b9343f13a75040a2816f35d01c80ced`.
- The archive extracted successfully and contained exactly these five files: `cp0_dependency_guard.py`, `cp0_qwen_smoke.ipynb`, `deployment-manifest.json`, `qwen_smoke.py`, and `requirements-isolated.txt`.
- Individual downloaded SHA-256 values and machine-readable validation are recorded in [`docs/CP0_DEPLOYMENT_EVIDENCE.json`](../CP0_DEPLOYMENT_EVIDENCE.json). The downloaded deployment manifest hash is `0d7bfc8eb79a53aa4863ffd435386a321ed0384786ba76bb290fff0feaf4e6c1`.
- The downloaded deployment manifest binds source and manifest commit `22290c25571e181cc72fb9f3ef36199c42abc808`, and the submission notebook matches approved source hash `db01d6cf9848e531053a66571679fb803ee805355b927769c86ed8cb0ffac889`.
- `python3 tools/cp0_deployment.py --manifest docs/CP0_DEPLOYMENT_MANIFEST.json --verify` passed against the reconciled version-4 manifest. Repository compilation and `repo_guard` checks also passed.
- The 18-test behavioral/regression suite passed with zero failures (`python3 -m unittest discover -s tests -v`). This is local deterministic evidence; it is not a claim that the full Qwen model executed on Kaggle.

## 12. Scientific, ethical, and technical limitations

Persona vectors may be correlated, layer- and prompt-sensitive, and may trade off capability or empathy. Synthetic scenarios cannot establish clinical validity. Public dialogue data may contain bias or identifying material despite licensing. LLM judges can overrate safety; human review is required. Crisis routing must not imply emergency-service contact. The current repository has no full dataset, no external deployment, and no claim of full Qwen model execution on Kaggle.

## 13. Unresolved blockers and human decisions

1. Inspect the synchronization-evidence commit and resulting GitHub Actions run.
2. Confirm dataset licenses and whether CounselBench raw data may be stored or only referenced.
3. Independently run the approved submission notebook if full GPU execution evidence is required; synchronization evidence itself does not claim model execution.
4. Approve pilot sample sizes and pre-register meaningful-improvement/degradation thresholds.

## 14. Exact manual verification instructions

From the project root:

```sh
python3 -m unittest discover -s tests -v
python3 tools/repo_guard.py
```

For Kaggle, follow `docs/ML_SMOKE_TEST.md`, enable internet and use only one GPU for the model, run both notebook cells, and save the output directory. Do not add weights, datasets, secrets, or private conversations to Git.

## 15. Proposed CP1 assignments

- **codex-luna-high:** finalize dataset/licensing decisions, freeze the pre-registration and analysis plan, review worker branches, and integrate only after human approval.
- **codex-luna1:** implement persona-vector extraction and hidden-state intervention modules against `specs/INTERFACES.md`; add unit fixtures and measured Kaggle results after approval.
- **codex-luna2:** add the versioned experiment runner, manifest/checkpoint plumbing, and optional FastAPI/Next.js/Qdrant/Docker Compose integration tests without changing safety policy semantics.

## Pre-commit reconciliation

The intended commit contains only reviewed text/code/notebook/test/workflow files listed above. The repository guard and pre-commit hook must run against the actual staged index. Ignored `.DS_Store`, Python caches, local datasets, model files, credentials, and generated artifacts are excluded. The GitHub Actions workflow is configured and the latest pre-evidence HEAD passed; this evidence commit will trigger a fresh run.

The staged review completed against 23 intended files: `git diff --cached --check`, `python3 tools/repo_guard.py`, `.githooks/pre-commit`, `python3 -m unittest discover -s tests -v`, and `python3 -m compileall -q tools tests ml` all passed. The review found no credentials, tokens, private health data, raw datasets, or model weights. Python 3.11/3.13/3.15 matrix checks were also reported passing by the infrastructure agent; hosted CI remains pending. The human-subset schema discrepancy was reconciled: `split` remains `extraction|development|held_out`, while the human subset is a blinded sampling manifest of held-out IDs.

## Gate

This report recommends `CP0_READY_FOR_HUMAN_REVIEW`. Do not mark `CP0_VERIFIED`, start CP1, construct the full dataset, run full persona-vector extraction, fine-tune, or deploy externally until the owner explicitly approves.
