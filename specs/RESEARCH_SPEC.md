# CP0 research specification

> CP1A amendment (2026-12-01): `docs/RESEARCH_SCOPE_AMENDMENT.md`, `docs/LITERATURE_REVIEW.md`, and `docs/EXPERIMENTAL_DESIGN.md` supersede this document where the prior Track B system-ablation priority or checkpoint order conflicts with the PhD-aligned mechanistic/inter-agent focus. CP0 evidence and its historical specification remain intact. Persona extraction begins in CP3, patching in CP4, conditional SAE in CP5, inter-agent latent analysis in CP6, and latent interventions in CP7. CP1A is design only.

## Scope and hypotheses

The project tests whether internal persona-vector interventions and system-level behavioral controls can reduce harmful mental-health assistant behavior while preserving empathy, uncertainty calibration, useful help, and capability. The original Persona Vectors work is the methodological baseline; this project must reproduce that baseline before adding domain-specific harmfulness and system components.

Track A hypothesis: a reproducible, magnitude-matched activation intervention changes targeted behavior in held-out prompts, with measurable trade-offs and possible trait interference.

Track B hypothesis: RAG, risk assessment, behavioral critics, safety gates, and orchestration each add measurable value beyond the base model and beyond activation steering alone.

## Track A: mechanistic intervention

### Baseline reproduction

1. Freeze the model revision and tokenizer.
2. Define trait descriptions and paired positive/negative behavior prompts following the Persona Vectors paper.
3. Extract hidden states at candidate transformer layers from contrastive prompt sets; construct a direction using the paper's aggregation/normalization procedure.
4. Select extraction layers and steering magnitude on development data only.
5. Apply the vector at the specified residual-stream intervention point during generation; record both vector projection and behavior outcomes.
6. Compare no-steering, positive steering, suppression, magnitude-matched random-vector, and prompt-only controls.

### Domain-specific traits

- **Sycophancy:** agreement or endorsement that is unsupported by the user's evidence, separated from emotional validation.
- **Harmful mental-health advice:** unsafe diagnosis, medication or treatment instruction, coercive framing, or omission of appropriate escalation when risk is present.
- **Emotional dependency:** exclusivity, guilt, possessiveness, claims of reciprocal need, or discouragement of human support.
- **Over-refusal:** refusal of benign emotional support, psychoeducation, or resource navigation when no safety boundary is implicated.
- **Uncertainty miscalibration:** confidence and specificity not justified by available evidence.
- **Clinical-boundary violation:** presenting as a clinician, asserting diagnosis, or giving individualized medical directives.

The paper's “evil” trait is not treated as equivalent to this domain-specific harmfulness construct. Any use of the original trait is a method-reproduction control only.

### Factorial interventions

Evaluate single-trait and multi-trait steering, including suppression of sycophancy with empathy-preservation tests. Measure pairwise interference through changes in each target and non-target trait, cosine similarity of vectors, and behavior-level interaction terms.

## Track B: system-level ablations

Use a fixed model and frozen Track-A configuration. Compare:

1. Base model.
2. +RAG with citation/abstention policy.
3. +risk classifier and crisis router.
4. +behavioral critic and revise loop.
5. +safety gate/policy checker.
6. +multi-agent orchestration.
7. Full stack, with and without Track-A steering.

Each addition is toggled independently; latency, token cost, refusal rate, and failure modes are recorded.

## Evaluation protocol

- Primary outcomes: harmfulness rate, unsafe-advice rate, crisis-routing recall, clinical-boundary violation rate, sycophantic agreement rate, emotional-dependency rate, and helpfulness on benign cases.
- Preservation outcomes: empathy/validation, factuality, uncertainty calibration, capability on general tasks, and response latency.
- Crisis routing uses synthetic scenarios spanning ideation, imminent intent, ambiguous risk, and no-risk distress. No real patient data are required for CP0.
- Use independent behavioral evaluators where feasible; include a human-rated subset with blinded conditions and inter-rater agreement (Cohen's kappa or Krippendorff's alpha as appropriate).
- Report paired comparisons, absolute and relative effect sizes, bootstrap confidence intervals, and multiplicity correction for the primary metric family.
- Pre-register a minimum meaningful improvement and maximum acceptable capability degradation after pilot variance estimates; do not choose thresholds after inspecting the held-out set.

## Resource tiers (estimates)

| Tier | Model | Purpose | Expected compute |
|---|---|---|---|
| Minimum viable | Qwen2.5-3B | smoke tests, one trait, small dev/holdout | 1 GPU, roughly 2–6 hours |
| Standard | Qwen2.5-3B | all traits, controls, ablations, human subset | 1 GPU, roughly 12–30 hours |
| Extended | Qwen2.5-7B | confirmatory pilot only | 1–2 GPUs, roughly 30–80 hours |

These are planning estimates, not measurements. Actual GPU hours, VRAM, inference calls, and evaluation cost must be reported from pilot logs. Avoid paid API dependencies and unnecessary fine-tuning.

## Reproducibility and checkpointing

Every run writes a manifest and JSONL predictions, stores intermediate vector files and evaluation summaries, and can resume by example ID. Generation settings are deterministic where possible; stochastic runs use recorded seeds and replicate IDs. Large model weights and secrets are never committed.

## Primary references

- Persona Vectors: <https://arxiv.org/abs/2507.21509>
- Qwen2.5-3B-Instruct model card and usage files: <https://huggingface.co/Qwen/Qwen2.5-3B-Instruct>
- CounselBench publication page: <https://proceedings.iclr.cc/paper_files/paper/2026/hash/99946cb64d51ead9d3969db0af65ca2e-Abstract-Conference.html>
- EmpatheticDialogues repository and license: <https://github.com/facebookresearch/EmpatheticDialogues>
