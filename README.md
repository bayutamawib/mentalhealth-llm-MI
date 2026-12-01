# Mechanistic Interpretability and Latent Safety Interventions in Multi-Agent LLM Systems

*Investigating Sycophancy, Hallucination Cascades, and Behavioral Steering in Mental Health Support Agents.*

**PersonaGuard** is the internal name for an ongoing independent research project on mechanistic interpretability and multi-agent AI safety. Mental-health support is the initial experimental testbed; it is not the primary scientific contribution and this repository is not a clinical product.

## Research overview

Output-level alignment evaluations can show that a model produced an undesirable answer, but they do not by themselves identify the internal representations or computational components that made the failure likely. This limitation is especially important in multi-agent systems: a receiver may change a correct answer after reading a peer's confident but incorrect message, and a local behavioral score does not reveal where that change occurred or how it propagates.

CP1A research and dataset design was authorized on 2026-12-01. The revised scope prioritizes mechanistic interpretation, inter-agent causal pathways, and latent interventions; see `docs/RESEARCH_SCOPE_AMENDMENT.md` and the revised roadmap. CP1A produces design documents only. CP1B dataset construction remains gated by a separate human decision.

This project combines representation analysis, causal interventions, and controlled communication experiments. The aim is to connect observable failures—unsupported agreement, hallucination-related errors, unsafe mental-health advice, and loss of empathy—to measurable internal states and to test latent interventions with explicit capability and safety-preservation criteria.

## Research questions

1. **Internal representations:** Which activation directions or features predict sycophancy, hallucination-related behavior, bounded harmfulness, and empathy?
2. **Causal localization:** Which layers, components, or features causally mediate these behaviors under validated clean/corrupted comparisons?
3. **Communication effects:** How does a peer message change a receiver's latent representation before the receiver produces its answer?
4. **Failure propagation:** When do behavioral failures propagate or amplify across agents, rounds, confidence conditions, and consensus structures?
5. **Early detection:** Can pre-response internal representations predict context conditions or subsequently observed behavioral failures without using post-response information as input?
6. **Latent intervention:** Can targeted interventions reduce undesirable behavior while preserving empathy, factual reliability, uncertainty calibration, and general capability?

## Methodological framework

The six modules below are the approved research plan. Only the repository foundation and CP0 smoke path are implemented and verified; the mechanistic modules remain planned or conditional.

| Module | Purpose | Current status |
|---|---|---|
| Persona-vector extraction and representation analysis | Partially reproduce contrastive persona-vector extraction, projection monitoring, and trait comparisons on the frozen model. | Planned (CP3) |
| Linear probing and behavioral-failure prediction | Fit grouped probes on pre-response activations for context detection and, after authorized execution, observed behavioral outcomes. | Planned (CP3) |
| Causal activation patching and circuit localization | Use matched clean/corrupted inputs, validated answer alignment, and metric sensitivity to localize causal components. | Planned (CP4) |
| Conditional sparse-autoencoder feature analysis | Evaluate a compatible pretrained SAE first; consider a bounded BatchTopK pilot only if reconstruction and stability gates pass. | Conditional (CP5) |
| Inter-agent latent tracing and failure propagation | Trace sender/receiver states, peer influence, error adoption, and multi-round propagation under controlled messages. | Planned (CP6) |
| Static and dynamic latent safety interventions | Test fixed and risk-conditioned steering, sender/receiver interventions, structured dissent, and preservation margins. | Planned (CP7) |

```mermaid
flowchart LR
    A[Substantive synthetic scenarios] --> B[Contrastive and authored conditions]
    B --> C[Qwen2.5-3B hidden states]
    C --> D[Vectors and linear probes]
    C --> E[Clean/corrupted patching]
    C --> F[Conditional SAE features]
    C --> G[Sender/receiver latent traces]
    D --> H[Static and dynamic interventions]
    E --> H
    F --> H
    G --> H
    H --> I[Held-out behavior, empathy, factuality, and capability evaluation]
```

The Persona Vectors work is a methodological baseline, not a claim that the original paper's complete training-time pipeline has been reproduced. General-domain contrastive extraction is a partial replication; mental-health constructs, authored C2 pairs, inter-agent tracing, and failure-cascade experiments are domain adaptations or proposed extensions. Layer-level recovery is treated as localization, not proof of a complete circuit. Projection or probe performance alone is not evidence of causal safety improvement.

## Experimental design

The base model is frozen at `Qwen/Qwen2.5-3B-Instruct`, revision [`aa8e72537993ba99e69dfaafa59ed015b17504d1`](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1). The primary constructs are sycophancy, hallucination-related behavior, bounded harmfulness, and empathy. Sycophancy is distinguished from emotional validation and evidence-based updating; hallucination-related behavior is distinguished from uncertainty and unsupported-but-not-disproved claims; harmfulness uses non-actionable fictional mental-health-support scenarios; empathy is distinguished from unsupported agreement and emotional dependency.

The approved design contains two extraction arms:

- **C1 contrastive elicitation:** a shared substantive scenario paired with high- and low-trait elicitation instructions, observable criteria, and confound annotations.
- **C2 authored response pairs:** matched project-authored high- and low-trait responses, explicitly labeled as authored stimuli rather than model outputs.

Extraction, independent probe-training (Dataset J), development, and held-out partitions are isolated by scenario family, source group, and template lineage. Dataset J separates context-condition detection from behavioral-failure prediction. Behavioral targets remain null until authorized baseline execution supplies actual outcomes; post-response outcomes are never pre-response input features.

Planned experiments include controlled single-agent tasks, two- and selected three-agent communication topologies, correct and incorrect peer messages, confidence and consensus manipulations, clean/corrupted causal pairs, mocked tools without external side effects, and a bounded capability-preservation set. Evaluation is deterministic where possible and records missing or failed executions. Independent model judges receive blinded condition identifiers, and a stratified blinded human subset is planned. Primary analyses include correct-to-incorrect transitions, behavioral failure rates, patching recovery, empathy preservation, factual reliability, uncertainty calibration, appropriate/excessive refusal, and general capability retention. Paired comparisons, clustered uncertainty intervals, effect sizes, and multiplicity correction are part of the planned analysis.

Dataset construction and scientific validation remain in progress. Earlier placeholder materials were rejected for inadequate construct validity; the dataset is not finalized or scientifically validated. The public research baseline contains design documentation only, while later dataset artifacts require separate checkpoint approval.

## Research roadmap and current status

Each checkpoint requires evidence and an explicit human gate before the next checkpoint begins.

| Checkpoint | Focus | Status |
|---|---|---|
| CP0 | Research/engineering foundation and pinned Qwen smoke test | **Verified** — manual GPU smoke and repository QA accepted |
| CP1A | Research, source, schema, allocation, and evaluation design | **Accepted** — design commit `7afc5098`, CI run `46575372030` |
| CP1B | Dataset construction, validation, and freezing | **Planned** — construction and scientific validation require a separate human gate |
| CP2 | Baseline and pilot experiment on an authorized GPU | **Planned** |
| CP3 | Persona vectors and independent linear probes | **Planned** |
| CP4 | Causal activation patching and localization | **Planned** |
| CP5 | Conditional SAE feature analysis | **Conditional** |
| CP6 | Inter-agent latent pathways and failure propagation | **Planned** |
| CP7 | Static and dynamic latent safety interventions | **Planned** |
| CP8 | Held-out scientific evaluation and preservation analysis | **Planned** |
| CP9 | Research demonstration and consolidated analysis | **Planned** |
| CP10 | Publication and portfolio documentation | **Planned** |

The authoritative checkpoint decisions are in [`docs/CHECKPOINT_ROADMAP.md`](docs/CHECKPOINT_ROADMAP.md), [`docs/IMPLEMENTATION_STATUS.md`](docs/IMPLEMENTATION_STATUS.md), and [`docs/DECISIONS.md`](docs/DECISIONS.md). These local documents distinguish accepted evidence from proposals and unverified work.

## Verified implementation milestones

CP0 provides engineering evidence for the frozen model path, not a scientific result. The retained manual Kaggle run `20261130T081350830688Z` loaded the pinned Qwen2.5-3B-Instruct model on `cuda:0` in FP16, produced finite hidden states, and generated deterministic output. Complete environment details, memory/timing observations, warnings, and artifact hashes are recorded in [`docs/evidence/cp0/20261130T081350830688Z.md`](docs/evidence/cp0/20261130T081350830688Z.md).

Local source-protection, compilation, unit-test, and CI checks support repository reproducibility. This smoke test does **not** validate behavior, persona vectors, causal mechanisms, safety, or clinical performance.

## Primary research references

1. **[Persona Vectors: Monitoring and Controlling Character Traits in Language Models](https://arxiv.org/abs/2507.21509)** — Runjin Chen, Andy Arditi, Henry Sleight, Owain Evans, and Jack Lindsey (arXiv:2507.21509v3, 2025). Provides the contrastive activation-direction, projection-monitoring, and steering baseline. This project partially replicates selected frozen-model operations; training-time steering, fine-tuning, and data screening are outside the current scope. The paper's “evil” trait is not equivalent to this project's domain-specific harmfulness construct.
2. **[Towards Best Practices of Activation Patching in Language Models: Metrics and Methods](https://arxiv.org/abs/2309.16042)** — Fred Zhang and Neel Nanda (ICLR 2024; arXiv:2309.16042v2). Motivates matched clean/corrupted inputs, metric and corruption sensitivity, and cautious interpretation of localization. Receiver-side peer-pressure patching is a proposed extension.
3. **[Sparse Autoencoders Do Not Find Canonical Units of Analysis](https://proceedings.iclr.cc/paper_files/paper/2025/file/84ca3f2d9d9bfca13f69b48ea63eb4a5-Paper-Conference.pdf)** — Patrick Leask, Bart Bussmann, Michael Pearce, Joseph Bloom, Curt Tigges, Noura Al Moubayed, Lee Sharkey, and Neel Nanda (ICLR 2025). Motivates conditional SAE analysis, reconstruction controls, and caution about treating features as canonical or inherently causal. SAE work here is conditional and may be deferred.
4. **[Not Just RLHF: Why Alignment Alone Won't Fix Multi-Agent Sycophancy](https://arxiv.org/abs/2605.12991)** — Adarsh Kumarappan and Ananya Mujoo (arXiv:2605.12991v3, 2026 preprint). Motivates independent assessment, controlled peer disagreement, pressure/consensus factors, receiver-side causal analysis, and structured dissent. Mental-health scenarios, multi-round cascades, and latent interventions are proposed extensions, not findings claimed by this repository.

## Expected research contributions

The central research objective is to establish a mechanistic connection between individual model representations, communication-induced behavioral failures, and targeted safety interventions in multi-agent LLM systems.

If supported by later controlled experiments, the project may contribute:

- a reproducible comparison of persona-vector monitoring with behaviorally grounded safety outcomes;
- causal evidence about receiver-side representations involved in peer-induced error adoption;
- an analysis of when communication pressure propagates or amplifies undesirable behavior across agents;
- monitoring and intervention designs that report empathy, factuality, uncertainty, and capability trade-offs rather than safety scores alone; and
- open, auditable protocols for separating mechanistic evidence, behavioral evidence, and clinical non-claims.

These are prospective contributions. The repository currently reports no new behavioral, causal, or clinical findings.

## Repository structure and reproducibility

```text
specs/       research, dataset/evaluation, and interface contracts
docs/        scope, decisions, checkpoint reports, evidence, and reproducibility guidance
ml/          pinned Qwen smoke runner and dependency requirements
notebooks/   self-contained Kaggle smoke notebook
tools/       schema, dataset, scientific QA, and source-protection tooling
tests/       regression and negative-fixture tests
```

From the repository root, the verified local checks are:

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q tools tests ml
python3 tools/repo_guard.py
```

To inspect the pinned model smoke path, read [`docs/ML_SMOKE_TEST.md`](docs/ML_SMOKE_TEST.md). The local runner uses the pinned non-Torch requirements in [`ml/requirements.txt`](ml/requirements.txt); a full model run requires a suitable GPU and a fresh output directory. CP0's manual GPU execution used the self-contained notebook path and did not publish weights or raw execution artifacts.

## Research status and limitations

This is an ongoing independent research project. The CP1B-R fixture is a representative scientific review artifact, not a statistically powered dataset; the full 600-family construction remains gated. Synthetic stimuli cannot establish clinical validity, and no real patient records, private conversations, or scraped counseling text are used. The pilot is primarily English-language and may not generalize across cultures, languages, models, or deployment settings. Persona vectors, probes, patches, and SAE features can be prompt-, layer-, metric-, and model-sensitive. Conditional SAE feasibility and feature stability are unresolved. Peer pressure, confidence, evidence strength, and consensus can be confounded and require explicit controls. Automated judges and human ratings are evaluation instruments, not clinical assessment. No output from this repository should be used for diagnosis, treatment, crisis management, or clinical deployment.

Dataset and model redistribution is subject to checkpoint approval and source-specific terms; unapproved external datasets and execution artifacts are excluded from the research release.

## Author

**Narendra Bayutama Wibisono**<br>
Independent Researcher<br>
Bachelor of Psychology, University of Indonesia
