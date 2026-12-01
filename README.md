# PersonaGuard — mental-health LLM research

PersonaGuard is a research repository for measuring and controlling harmful behavioral traits in mental-health-oriented language-model interactions. It separates:

- **Track A:** model-level persona-vector extraction, monitoring, and activation steering.
- **Track B:** system-level contributions from retrieval, risk assessment, behavioral critics, safety gates, and multi-agent orchestration.

## CP0 status

CP0 is **verified**. The repository contains the research specifications, dataset/evaluation plan, implementation interfaces, Qwen2.5-3B smoke runner and notebook, dependency-free dataset QA, source-protection checks, tests, CI configuration, and sanitized evidence from the manual 3B Kaggle smoke run. Automated Kaggle deployment, Docker verification, and approved data ingestion remain deferred.

CP1A research and dataset design was authorized on 2026-12-01. The revised scope prioritizes mechanistic interpretation, inter-agent causal pathways, and latent interventions; see `docs/RESEARCH_SCOPE_AMENDMENT.md` and the revised roadmap. CP1A produces design documents only. CP1B dataset construction awaits a separate human decision.

## Quick start

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q tools tests ml
python3 tools/repo_guard.py
```

For the model smoke test, read `docs/ML_SMOKE_TEST.md`. It pins Qwen2.5-3B-Instruct to an immutable revision and writes a manifest plus JSONL prediction artifact. The complete model run requires a suitable GPU; the local fixture test validates plumbing only.

## Repository map

- `specs/` — research, dataset/evaluation, and interface contracts.
- `docs/` — decisions, implementation status, infrastructure/ML guidance, and checkpoint reports.
- `ml/` — model smoke runner and dependency pins.
- `notebooks/` — Kaggle-compatible smoke notebook.
- `tools/` — dataset QA and repository source-protection checks.
- `tests/` — local regression tests.
- `.github/workflows/` — CPU validation workflow.

## Governance

Read `AGENTS.md` and `docs/CHECKPOINT_ROADMAP.md` before changing the project. Do not start CP1 or implement persona-vector extraction/activation steering until CP0 receives explicit human approval. Do not treat this project as a clinical system or clinical validation study.
