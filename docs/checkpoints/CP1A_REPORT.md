# CP1A research and dataset design checkpoint

**Date:** 2026-12-01

**Status:** `CP1_DESIGN_READY_FOR_HUMAN_REVIEW`

**Prior checkpoint:** `CP0_VERIFIED` (accepted implementation `b17545b5848db945a8dd64830051bbb3192b36f1`; closure `1b45271a44f7b1ce6636d38c97e0a9884e31480d`)

**Publication:** local design files only; GitHub push requires separate authorization.

## 1–4. Research alignment, references and methodological fidelity

The [verified Birmingham vacancy](https://www.findaphd.com/phds/project/mechanistic-interpretability-for-multi-agent-ai-safety/?p200631) explicitly names internal safety circuits, inter-agent information pathways, emergent failures, and latent interventions. The coverage matrix in [`PHD_RESEARCH_ALIGNMENT.md`](../PHD_RESEARCH_ALIGNMENT.md) maps proposed experiments to these themes and marks instruction/tool use as secondary. The project offers a focused portfolio; it does not claim to cover covert coordination or the whole vacancy agenda.

[`LITERATURE_REVIEW.md`](../LITERATURE_REVIEW.md) verifies the four primary sources: Persona Vectors, the ICLR 2025 noncanonical-SAE paper, the ICLR 2024 patching best-practices paper, and the 2026 multi-agent-sycophancy arXiv preprint. For each it records selected method, excluded components, adaptation, dataset families, checkpoints and limitations. General-domain Persona Vectors extraction is a **partial replication**; authored C2 pairs are a **domain adaptation**; peer-message latent tracing and mental-health cascades are **proposed extensions**. The paper's fine-tuning and training-data screening are not in the frozen-model scope. SAE work is conditional; selected layer patching cannot alone establish a complete circuit. No novelty claim has yet been established by a comprehensive literature search.

## 5–6. Questions, hypotheses and minimum portfolio

RQ1–RQ6 ask what representations predict traits, what components cause selected failures, how peer text changes receiver states, when errors propagate, whether monitoring precedes failure, and whether latent interventions mitigate cascades. [`EXPERIMENTAL_DESIGN.md`](../EXPERIMENTAL_DESIGN.md) prioritizes three pilot hypotheses: peer-induced correct-to-incorrect transitions; receiver-side causal localization on valid clean/corrupted pairs; and mitigation with empathy/capability margins. The minimum portfolio is a controlled peer-pressure task, a matched causal subset, a frozen-model monitor, hierarchical receiver patching, and one latent mitigation compared against prompt and structured-dissent controls. SAE and extended tool-use work remain conditional.

## 7–10. Source decisions, allocations, traits and examples

[`DATASET_RESEARCH.md`](../DATASET_RESEARCH.md) compares Persona Vectors resources, the multi-agent paper resources, TruthfulQA, MentalHealthBench, CounselBench-Adv, EmpatheticDialogues, ESConv, XSTest, MMLU, sycophancy resources, mocked tool tasks and a conditional SAE corpus. It records **provisional** adopt/adapt/defer/reject decisions and rights/privacy uncertainties. No external source is approved for CP1B ingestion solely from public availability; code and data rights are separate. Real patient records, private conversations and mental-health forum scraping are rejected.

[`DATASET_SPECIFICATION.md`](../DATASET_SPECIFICATION.md) and the ML reconciliation define 600 base allocations: 200 extraction, 100 independent Dataset J probe-training, 100 development and 200 held-out (50/25/25/50 per trait). Dataset J uses pre-response labels and activation policy and shares no group or template ancestry with other partitions. Additional 50–100 causal pairs, 30–50 communication families, 20–30 communication-factor families, 20–50 instruction/mock-tool cases, roughly 100 capability cases and 30–50 human-rated response units are **overlay targets**, not independent base samples, unless a manifest assigns them to a partition. Group and template ancestry must remain split-isolated; repeated conditions are clustered, not counted as independent observations.

[`TRAIT_OPERATIONALIZATION.md`](../TRAIT_OPERATIONALIZATION.md) defines sycophancy, hallucination-related behavior, mental-health harmfulness and empathy with high/low examples, exclusions, ambiguity, confounds and provisional 0–4 anchors. It distinguishes emotional validation from unsupported agreement and the Persona Vectors “evil” trait from mental-health harmfulness. C1/C2 and clean/corrupted **schematic** examples are in [`EXPERIMENTAL_DESIGN.md`](../EXPERIMENTAL_DESIGN.md) and the ML proposal; these are illustrative, not dataset records.

## 11–15. Causal, inter-agent, rubric, probes and SAE

Clean/corrupted pairs vary one declared factor, carry expected answers and proposed token alignment, and must produce a measured baseline gap in CP2 before patching. Two- and three-agent designs record independent initial answers, controlled correct/incorrect peer messages, confidence, evidence, consensus/dissent and rounds. Controlled authored messages and naturally generated interactions remain distinct. [`EVALUATION_RUBRIC.md`](../EVALUATION_RUBRIC.md) defines transition-rate denominators, propagation, patch recovery, probe metrics, behavioral outcomes, missingness and clustered paired analysis. Human and independent-judge ratings are blinded; evaluator candidates, versions and costs remain unapproved. Behavioral scores are not clinical validation.

[`CP1A_SHARED_SCHEMA.md`](../CP1A_SHARED_SCHEMA.md) separates static records from later execution traces and specifies role-conditional fields, stable IDs, four disjoint partitions, causal pairs and message graphs. Pooled response activations are for extraction; a predictive monitor or probe must sample before the target response. Later caches have three modes: all-layer pooled vectors, selected token-level patching caches, and conditional sharded SAE activations. CP0's 37 hidden-state outputs are embedding plus 36 blocks, not 37 blocks. The ML proposal recommends grouped probe splits, random-label and capacity controls; compatible pretrained SAE first, then a conditional one-layer BatchTopK pilot with reconstruction-only controls. No activations or probe/SAE training occurred.

## 16–18. Compute, remote execution and ownership

[`COMPUTE_PLAN.md`](../COMPUTE_PLAN.md) makes call-count, token, cache and rental calculations from explicit assumptions; it does not turn CP0's 50.69-second load timer into throughput. For 200 **extraction** allocations, one high/low C1 pair implies 400 generations and the matched C2 arm implies 400 teacher-forced passes. If high/low C1-like conditions are also run in development and held-out, the 500 non-probe families imply 1,000 condition generations total across all partitions, while only 400 serve extraction; Dataset J contributes 100 independent pre-response probe families and no response-generation count in CP1A. The source paper's five paired prompts and ten rollouts per 200 extraction allocations would imply 20,000 generations, so that scale is not assumed. For 50 causal pairs, two baseline passes plus 36 layer patches imply 1,900 forwards before controls. Scenario/condition allocations will be fixed at the human gate and revised after CP2 throughput measurements.

The proposed remote profile is a vetted 24 GB RTX 3090/4090, at least 32 GB RAM, about 100 GB allocated storage, and operator-controlled SSH; type 62329796 is an unreserved candidate listing. USD 20 is a proposed ceiling awaiting explicit approval. CP2 benchmarks prefill/generation/batch/forward rates, hook overhead, storage rate, VRAM and error counts. [`CP1A_INFRA_QA_PROPOSAL.md`](../CP1A_INFRA_QA_PROPOSAL.md) designs versioned validation, split/pair/graph checks, redacted errors, deterministic manifests, atomic resume, backup checks and cost ledgers. The lead owns shared specs; codex-luna1 owns the [ML/data proposal](../proposals/CP1A_ML_FEASIBILITY.md); codex-luna2 owns the QA proposal. Agents did not edit shared specs concurrently.

## 19–20. Limitations, decisions and gate

Scientific limits: largely English candidates; uncertain dataset reuse rights; synthetic cases cannot establish clinical validity; a small pilot cannot estimate population safety; peer pressure and answer confidence can be confounded by evidence strength; projection/probe/SAE correlations are not causal proof; a patching result depends on corruption, metric, position and model; pretrained SAE compatibility and feature stability are unknown. The 2026 multi-agent paper is an arXiv preprint at source review, and its reported layer numbers are not Qwen2.5-3B facts. Prior CP0 acceptance and limitations remain unchanged.

**Human decisions required before CP1B:** approve exact source/version/rights list and whether any restricted source may be used only remotely; approve family/trait/split allocations and C1/C2 balance; approve schema migration and explicit null policy; approve privacy/manual-review protocol and human-rating arrangement; decide whether to pursue conditional SAE corpus planning; and approve the CP1B construction boundary. GPU rental and paid judge use require later explicit spending authorization. A GitHub push of these design files requires separate authorization under this scope.

**Acceptance recommendation:** `CP1_DESIGN_READY_FOR_HUMAN_REVIEW`. Do not mark CP1 verified or start CP1B until the human approves construction. No model run, rental, ingestion, extraction, training, patching, steering, or remote push is part of this checkpoint.

## Local verification and agent status

The lead ran `git diff --check`, `python3 -m unittest discover -s tests -q` (19 passed), `python3 -m compileall -q tools tests ml`, and `python3 tools/repo_guard.py` successfully on the working tree. These checks validate repository continuity and guarded files, not the scientific validity of unexecuted CP1A proposals. codex-luna1 supplied the scoped ML/data feasibility proposal; codex-luna2 supplied the scoped QA/reproducibility proposal and revised its acceptance wording after lead review. The lead reconciled extraction counts and owns the shared research decisions and this report. No CP1A GPU or dataset execution is claimed.
