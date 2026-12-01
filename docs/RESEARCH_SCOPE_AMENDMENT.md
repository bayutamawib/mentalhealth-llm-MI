# CP1A research scope amendment

**Date:** 2026-12-01. **Status:** design in progress. CP0 remains verified.

## Objective and priority

Study safety-relevant internal representations, causal components, information transfer through text between agents, and latent interventions. Mental-health support is the experimental testbed. The minimum viable portfolio prioritizes (1) objectively checkable peer-induced error adoption and sycophancy, (2) layer/component localization, and (3) causal mitigation with empathy/capability checks. RAG, product development, and system orchestration remain secondary scientific extensions.

## Approved design choices

- **A2:** primary negative traits are sycophancy, hallucination-related behavior, and mental-health-specific harmfulness; empathy is the positive trait. Secondary outcomes receive behavioral scores without automatically receiving separate vectors.
- **B3:** research datasets plus controlled synthetic datasets, with source approval before ingestion.
- **C3:** two identifiable extraction arms: contrastive elicitation instructions (C1) and authored response pairs (C2). Teacher forcing C2 is a domain adaptation, not exact Persona Vectors replication.
- **D4:** deterministic checks, independent model judges, and blinded human ratings.
- **E4/F4:** pilot first; general-domain method replication precedes domain adaptation, extensions, and multi-agent safety evaluation.
- **H2:** frozen base model; linear probes and conditional limited SAE analysis in later checkpoints. No LLM fine-tuning is required.

## Fidelity boundaries

Persona Vectors also studies fine-tuning effects, preventative steering during training, and training-data screening; only selected frozen-model extraction, monitoring, and inference-time steering will be partially replicated. The SAE paper develops BatchTopK in the context of meta-SAEs and shows sparse features are not necessarily canonical; a limited BatchTopK pilot is conditional. The patching paper demonstrates sensitivity to metrics and corruption procedures; later layer-level localization cannot alone establish a full circuit. The multi-agent sycophancy paper examines peer pressure, patching, and dissent; proposed mental-health and cascade extensions are new study designs, not findings from that paper.

## Gate

CP1A ends with a consolidated design report and a human source/allocation decision. CP1B starts only after explicit approval. No full dataset, model inference, activation extraction, probe/SAE training, activation patching, steering, GPU rental, or remote push occurs during CP1A.
