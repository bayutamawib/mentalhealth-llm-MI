# Checkpoint roadmap

The project advances only after explicit human approval at each gate.

1. **CP0 — Research and engineering foundation:** specifications, interfaces, repository/QA foundation, smoke tests, reproducibility plan. Gate: `CP0_READY_FOR_HUMAN_REVIEW`.
2. **CP1 — Dataset engineering:** approve sources, author synthetic scenarios, build manifests, validate provenance/licensing, freeze extraction/development/held-out splits. No persona-vector extraction or activation steering.
3. **CP2 — Baseline and pilot experiment:** run the unsteered Qwen2.5-3B baseline, calibrate pilot variance, finalize sample sizes and meaningful-improvement/degradation thresholds.
4. **CP3 — Persona-vector extraction:** reproduce the original Persona Vectors extraction pipeline and validate trait directions on development data.
5. **CP4 — Static activation steering:** evaluate fixed single-trait and multi-trait steering, random-vector controls, interference, empathy preservation, and capability trade-offs.
6. **CP5 — Dynamic multi-trait steering:** evaluate controller thresholds, risk-conditioned routing, uncertainty handling, and stability across turns.
7. **Subsequent checkpoints:** safety-gate validation, RAG ablations, multi-agent integration, held-out/human evaluation, application development, and publication/release review.

Each checkpoint requires a dated report, actual execution evidence, unresolved limitations, and an explicit human decision before the next checkpoint starts.
