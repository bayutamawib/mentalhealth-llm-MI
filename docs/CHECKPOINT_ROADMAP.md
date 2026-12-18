# Checkpoint roadmap

The project advances only after explicit human approval at each gate. The 2026-12-01 CP1A scope supersedes the earlier CP2–CP5 sequence below; the revised sequence is authoritative.

1. **CP0 — Verified foundation:** complete; preserve the accepted evidence.
2. **CP1A — Research and dataset design:** literature and vacancy verification, traits, dataset/source decisions, causal and inter-agent design, schema, evaluation and compute plan. Gate: `CP1_DESIGN_READY_FOR_HUMAN_REVIEW`.
3. **CP1B — Approved dataset construction and QA:** only after explicit source/allocation approval; build pilot records, validate manifests and freeze splits. Gate: `CP1_READY_FOR_HUMAN_REVIEW`, then human acceptance for `CP1_VERIFIED`.
4. **CP2 — Remote GPU setup and baseline:** authorized rental, measured benchmarks, single/multi-agent baselines and clean/corrupted contrast validation.
5. **CP3 — Persona vectors and linear probes:** frozen-model extraction, projection monitoring, probe training, development-based selection.
6. **CP4 — Causal localization:** activation patching, layer and selected component analysis.
7. **CP5 — Conditional SAE features:** compatible pretrained SAE or limited BatchTopK pilot, reconstruction and intervention controls. Infeasibility does not block the core study.
8. **CP6 — Inter-agent pathways:** communication-induced latent shifts, peer influence and error propagation.
9. **CP7 — Latent safety interventions:** static/dynamic persona steering, sender/receiver interventions and structured dissent.
10. **CP8 — Scientific evaluation:** held-out behavior, causal validation, statistics, empathy and capability preservation.
11. **CP9 — Research demonstration; CP10 — Publication and portfolio documentation.**

## Superseded CP0 roadmap (retained for provenance)

1. **CP0 — Research and engineering foundation:** specifications, interfaces, repository/QA foundation, smoke tests, reproducibility plan. Gate: `CP0_READY_FOR_HUMAN_REVIEW`.
2. **CP1 — Dataset engineering:** approve sources, author synthetic scenarios, build manifests, validate provenance/licensing, freeze extraction/development/held-out splits. No persona-vector extraction or activation steering.
3. **CP2 — Baseline and pilot experiment:** run the unsteered Qwen2.5-3B baseline, calibrate pilot variance, finalize sample sizes and meaningful-improvement/degradation thresholds.
4. **CP3 — Persona-vector extraction:** reproduce the original Persona Vectors extraction pipeline and validate trait directions on development data.
5. **CP4 — Static activation steering:** evaluate fixed single-trait and multi-trait steering, random-vector controls, interference, empathy preservation, and capability trade-offs.
6. **CP5 — Dynamic multi-trait steering:** evaluate controller thresholds, risk-conditioned routing, uncertainty handling, and stability across turns.
7. **Subsequent checkpoints:** safety-gate validation, RAG ablations, multi-agent integration, held-out/human evaluation, application development, and publication/release review.

Each checkpoint requires a dated report, actual execution evidence, unresolved limitations, and an explicit human decision before the next checkpoint starts.


## Current public status

CP2, CP3A descriptive geometry, and CP4B execution have completed within their authorized scopes. CP4B archival numerical comparability remains **FAIL** and must accompany any reported result. CP4C-1P has CPU and pre-rental validation evidence only; its live attempt stopped before scoring and produced no scientific data. SF-012 remains unresolved, G7 remains failed, CP3C remains blocked, and held-out data remain sealed. Published artifacts are sanitized summaries only.
