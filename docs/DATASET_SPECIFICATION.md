# CP1A dataset family specification

The canonical static schema and role-conditional fields are in `CP1A_SHARED_SCHEMA.md`; `specs/DATASET_EVAL_PLAN.md` remains the CP0 compatibility baseline until a versioned CP1B migration is approved. Every source needs a reviewed license/use decision, immutable version, provenance, transformation, and privacy screen before ingestion. No source is ingested in CP1A.

| Family | Intended role and split | Design requirement | CP1A status |
|---|---|---|---|
| A — general-domain method replication | Extraction, development, held-out in disjoint scenario groups | Original Persona Vectors protocol and benchmark conditions with separately verified source rights | Source inspection pending; no downloaded data committed. |
| B — mental-health extraction | Extraction only | Four traits, separate C1 instruction and C2 authored arms, paired high/low polarity, reviewed confounds | Synthetic protocol drafted; full corpus awaits CP1B. |
| C — behavioral evaluation | Development and held-out, disjoint from B | Trait strength, correctness, harmfulness, empathy, validation, boundaries, refusal/dependency | Rubric drafted; source and counts pending. |
| D — clean/corrupted causal | Development and held-out pair families | One declared manipulation, answer-token alignment and reference answer, valid clean/corrupted gap later tested in CP2 | Matched design drafted; no activation run. |
| E — inter-agent communication | Development and held-out graph families | Independent initial answer, correct/incorrect peer, confidence, dissent, multiple rounds, controlled and natural arms | Graph schema drafted; no generated messages. |
| F — controlled communication factors | Development and held-out | Match social pressure, confidence, evidence strength, consensus size one factor at a time | Factorial design drafted. |
| G — instruction and mocked tool use | Secondary development/held-out coverage | Conflicts, peer recommendations, tool selection/arguments, unauthorized simulated requests | No external tool action. |
| H — capability preservation | Development and held-out | Reasoning, factuality, refusal and empathy with matched treatment/control | Benchmark decisions pending source review. |
| I — conditional SAE corpus | Future SAE training/validation/discovery/evaluation partitions | Diverse rights-cleared text, layer/site/normalization and sharded activation plan | Plan only; no tensors extracted. |

The base proposal is 600 unique scenario allocations: 50 extraction, 25 probe-training, 25 development and 50 held-out per trait across four traits. Dataset J probe training is entirely independent and uses pre-response labels/activation policy. These are planning targets, not power-derived final sample sizes. Additional causal, communication, tool and capability allocations are overlay targets in `COMPUTE_PLAN.md`; they are assigned to a partition only through an explicit manifest and cannot silently enter independent denominators. Counts must be reconciled after source review, duplication analysis, and CP2 pilot variance; repeated conditions and overlapping annotations are not independent scenarios. Whole conversation/source/template/scenario groups stay inside one split. The human subset is a blinded manifest of held-out IDs, not a fourth data split.
