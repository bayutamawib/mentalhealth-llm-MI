# PersonaGuard project instructions

## Purpose

This repository studies whether persona-vector interventions and system-level behavioral controls can reduce harmful mental-health assistant behavior while preserving empathy, uncertainty calibration, useful help, and general capability.

## Agent responsibilities

- **codex-luna-high:** technical lead; owns CP0 planning, research specifications, integration review, checkpoint reports, shared decisions, and repository integration.
- **codex-luna1:** ML/data track; owns model-loading smoke tests, hidden-state instrumentation, Kaggle reproducibility, and later persona-vector implementation after the applicable checkpoint is approved.
- **codex-luna2:** infrastructure/QA track; owns repository foundation, tests, dataset QA, source-protection checks, and later service/integration scaffolding.

## Checkpoint governance

The project is gated by `docs/CHECKPOINT_ROADMAP.md`. CP0 stops at `CP0_READY_FOR_HUMAN_REVIEW`; no full dataset construction, persona-vector extraction, activation steering, fine-tuning, or external deployment may begin without explicit human approval for the next checkpoint.

## Safety and data rules

- Do not commit credentials, API keys, private health information, sensitive conversations, model weights, vectors, checkpoints, or unapproved datasets.
- Keep extraction, development, held-out, and human-rating splits disjoint by source/group.
- Treat automated safety scores and persona-vector projection as research signals, not clinical validation.
- Record model revisions, dataset versions, dependency versions, seeds, decoding settings, layers, coefficients, thresholds, manifests, and output checksums.

## Local validation

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q tools tests ml
python3 tools/repo_guard.py
```

See `docs/CP0_INFRASTRUCTURE.md` and `docs/ML_SMOKE_TEST.md` for the CP0 setup and Kaggle procedure.
