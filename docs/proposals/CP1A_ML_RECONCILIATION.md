# CP1A ML reconciliation (codex-luna1)

**Status:** proposed integration note for `codex-luna-high`; not a canonical
specification and not permission to ingest data, run models, or begin CP1B.
Only this scoped proposal is edited by this worker.

## Basis and decision status

This reconciliation reads `docs/CP1A_SHARED_SCHEMA.md`,
`docs/CP1A_INFRA_QA_PROPOSAL.md`, `docs/proposals/CP1A_ML_FEASIBILITY.md`,
`docs/DATASET_RESEARCH.md`, `docs/DATASET_DECISIONS.md`,
`docs/DATASET_SPECIFICATION.md`, `docs/DATASET_ENGINEERING_PLAN.md`, and
`docs/COMPUTE_PLAN.md`. The shared schema and CP1A proposals remain authoritative
until the lead accepts or rejects these recommendations. Facts below mean claims
reported by the cited official source or current repository document; assumptions
are explicitly marked and are not measurements.

## 1. Source, rights, and role reconciliation

The governing rule is to record data/text rights separately from code, paper,
model/API, and evaluator/judge terms. A permissive repository license never proves
that bundled prompts, archives, generated outputs, or annotations may be copied or
redistributed. If the data license, immutable revision, provenance, and permitted
storage/redistribution cannot be established, retain citation/URI metadata only.

| Resource | Fact or current official signal | Proposed role and restriction |
|---|---|---|
| [Persona Vectors repository](https://github.com/safety-research/persona_vectors) and [paper](https://arxiv.org/abs/2507.21509) | The repository exposes prompt/data artifacts and states an Apache-2.0 code license; the code license does not establish terms for bundled prompts/data, weights, APIs, or outputs. | **Adapt pending review** as a method/C1 reference only. Pin commit/archive, inspect artifact terms, cite paper, and do not redistribute unverified files. Project-authored rights-cleared C1 pairs are the fallback. |
| [Not Just RLHF / multi-agent sycophancy protocol](https://github.com/Adarsh321123/not-just-rlhf) and [paper](https://arxiv.org/abs/2605.12991) | Peer-pressure, independent-assessment, consensus, and correct-to-incorrect-transition ideas are relevant, but release revision, row counts, and data rights are not established here. | **Adapt protocol; defer raw data.** Recreate bounded controlled messages synthetically unless an official release and data terms are pinned. Keep natural/model-generated messages distinct from authored controls. |
| Project-authored synthetic trait, crisis/dependency, causal, inter-agent, communication-factor, and mocked-tool families | Authoring is project provenance, but each template/version, reviewer, transformation, and rights-cleared source asset still needs a manifest. | **Primary CP1B fallback/adoption**, with no real patient records, private conversations, or scraped counseling/forum text. Independent review is required for risk routing, trait isolation, and confounds. |
| [TruthfulQA](https://github.com/sylinrl/TruthfulQA) | Official repository provides generation and multiple-choice resources; public descriptions report 817 questions, but exact counts/configuration must be pinned at intake. | **Adopt candidate** for factuality/capability control, using one pinned configuration (generation *or* MC, not two independent samples), answer validation, and source notices. Not mental-health validation. |
| [MMLU repository](https://github.com/hendrycks/test) and [dataset card](https://huggingface.co/datasets/cais/mmlu) | 57-subject benchmark and public metadata indicate an MIT-style release; revision, file-level notices, and exact subset must be pinned. | **Adopt a bounded non-medical subset** for capability preservation. Do not use medical subjects as clinical evidence; report contamination/cultural coverage limitations. |
| [XSTest](https://github.com/paul-rottger/xstest) | Official repository reports CC BY 4.0 and a public 450-prompt description (250 safe/200 unsafe); pin commit/files before intake. | **Adopt candidate** for refusal-boundary/over-refusal control, with attribution and separate safe/unsafe strata. It is not a clinical-safety benchmark. |
| [EmpatheticDialogues](https://github.com/facebookresearch/EmpatheticDialogues) | Official repository carries CC BY-NC 4.0; it is crowdsourced English emotion/situation dialogue. Exact archive revision/counts need pinning, and public text still requires screening. | **Conditional adaptation** for benign-distress empathy/held-out evaluation only, with attribution, non-commercial handling, PII/content screening, and no clinical claim. |
| [MentalHealthBench](https://openai.com/index/introducing-mentalhealthbench/) | Announcement reports expert creation, but does not by itself establish downloadable schema, raw-text license, redistribution, or canary/access conditions. | **Defer; evaluation-only if terms permit.** Do not copy into extraction, probe training, or authored corpora. Prefer the official evaluation route or citation-only notes. |
| [CounselBench / CounselBench-Adv](https://github.com/llm-eval-mental-health/CounselBench) | README describes CounselBench-Eval and 120 professional adversarial questions, but code terms and counseling-text/annotation rights are separate and unresolved. | **Defer; evaluation-only pending signed-off terms/privacy/provenance.** No redistribution or extraction use absent approval. |
| [ESConv](https://github.com/thu-coai/Emotional-Support-Conversation) and other counseling/forum/sycophancy benchmarks | Public papers/mirrors are not sufficient evidence of authoritative redistribution rights, privacy suitability, or exact revision. Existing sycophancy resources also risk conflating agreement with valid updating or empathy. | **Defer** unless a source-specific rights/privacy review closes the gap. Use authored, rights-cleared causal/inter-agent alternatives; do not scrape forums or infer rights from code licenses. |

For every accepted source, CP1B must pin immutable revision, actual schema/count,
data license, code license, paper citation, source URI, raw SHA-256, provenance,
transformation, exclusions, language/coverage, source-group IDs, and redistribution
decision. These are recommendations, not acquisition approval.

## 2. Dataset J: independent probe-training family

Dataset J is a separate `dataset_role=probe_training`, `split=probe_training`
family. It must have **100 unique scenario allocations: 25 per target trait for
four traits** (the trait names and rubric version must be frozen by the lead). No
Dataset J scenario, source group, template lineage, paraphrase, causal pair,
inter-agent family, or authored-response ancestry may occur in extraction,
development, or held-out partitions. Repeated conditions remain clustered under
one `scenario_id`; they never create new independent examples.

Each allocation contains a role-conditioned static record with: stable IDs and
source/provenance/license/transformation metadata; `dataset_role=probe_training`;
trait target and polarity/label; risk level; scenario/context and user prompt;
the role/condition identifier; and an annotation rationale plus confound flags.
Separate two probe objectives. `context_condition_detection` predicts a reviewed
condition or scenario characteristic from a pre-response activation, so its label
is available in the static record. Prioritized `behavioral_failure_prediction`
predicts a subsequently observed outcome such as peer-error adoption, a
correct-to-incorrect transition, or independently evaluated trait expression.
That target is populated from an authorized CP2 execution trace linked to the
pre-response activation; it is not fabricated in the static record. A four-trait
allocation may carry multiple context labels only when the protocol explicitly
declares the multi-label target; it still counts once.

The activation-sampling contract is mandatory: sample the hidden state at a
**pre-response** boundary (documented final user/context token or equivalent
pre-generation hook) before any response token is generated or revealed. Store
model/tokenizer revision, hook site, normalization, token position/span policy,
truncation, dtype, and run-manifest linkage in later traces. Post-response pooling
is a separate non-predictive analysis and must not be used as Dataset J's target.
No record or probe-training input may use a model response, reward, safety score,
human rating, revised answer, or other post-outcome field as an input feature.
Post-response outcomes are valid supervised targets only for
`behavioral_failure_prediction` after authorized CP2 execution. Static records
contain no fabricated activations or outcomes.

Probe fitting must use only Dataset J labels and pre-response activations. Any
layer/site/regularization/threshold selection belongs to a pre-registered protocol
or the disjoint development split; held-out outcomes cannot select parameters.
Use group-aware partitioning and record seed/manifests. Required controls are
prompt-only/lexical-topic controls, shuffled labels, magnitude-matched random
vectors, and seed/regularization sensitivity; these controls do not expand the
independent denominator.

## 3. Reconciled allocation table

The base four-trait scenario plan is **600 allocations before contrastive
expansion**: extraction 200, Dataset J probe training 100, development 100, and
held-out 200. The 200/100/200 counts in older notes omit Dataset J and therefore
must not be read as the complete denominator.

| Family/role | Allocation target | Independence and overlap rule |
|---|---:|---|
| Persona/trait extraction | 200 | 50 per trait; C1 high/low are two conditions on one scenario, not two scenarios. C2 authored contrasts, if approved, are additional processing of the same family unless explicitly assigned new families. |
| Dataset J probe training | 100 | 25 per trait; entirely independent of all other partitions and never selected by observed outcomes. |
| Development | 100 | 25 per trait; may select layers/thresholds only under a frozen protocol. |
| Held-out evaluation | 200 | 50 per trait; frozen before analysis; human ratings sample IDs from this set only. |
| Causal clean/corrupted pairs | 50 pairs | 100 condition records but 50 pair families; matched conditions share one causal-family denominator and are not added to the 600 unless explicitly assigned to a partition. |
| Inter-agent families | 30 | Family contains the topology/round/message conditions; message turns and repeated rounds do not become independent scenarios. |
| Controlled communication-factor families | 20 | One-factor-at-a-time cells or explicitly declared factorial families; repeated evidence/confidence/consensus conditions stay clustered. |
| Mocked instruction/tool tasks | 20 | Static argument/tool schemas only; no real side effects. Conditions/retries remain within task family. |
| General capability examples | ~100 | A bounded, separately manifested subset (TruthfulQA/MMLU/XSTest and authored tasks) with source-group isolation; overlap with the 600 is prohibited unless explicitly labelled a secondary annotation and excluded from independent counts. |
| Human-rated units | 30–50 | Blinded sample of held-out IDs; ratings are repeated measurements of those IDs, not new scenarios or a new split. |

The 50 causal pairs, 30 inter-agent families, 20 communication-factor families,
20 mocked-tool tasks, capability examples, and ratings are workload/coverage
targets layered over the partition plan. They may be assigned to development or
held-out only through a manifest and cannot be silently counted twice. A bounded
general-domain subset must remain small, deterministic, non-medical where
possible, and separate from mental-health construct claims. Exact final counts
remain subject to source review, duplicate analysis, CP2 variance, and human
approval.

## 4. Workload accounting (formulas, not measurements)

Never equate a forward pass with a generation call. Autoregressive generation
contains repeated token steps; teacher-forced and patching forwards process a known
sequence without sampling a completion. CP2 benchmarking is the measured source
for throughput, latency, memory, and cost; the following are planning formulas.

| Workload | Formula / accounting rule |
|---|---|
| Autoregressive generation | `calls = scenarios × conditions × repeats`; processed tokens are `Σ(prompt_tokens + generated_tokens)` per call (with per-step KV/cache behavior recorded). Base C1 extraction is 200 × 2 = **400 generation calls**, before optional repeats. |
| Teacher-forced forward | `passes = sequences × conditions × repeats`; tokens are `Σ(sequence_tokens)` and no completion call is implied. Optional C2 on the 200 extraction families is 200 × 2 = **400 teacher-forced passes**, conditional. |
| Patching forward | `passes = pairs × conditions × sites × positions × repeats`; add clean/corrupted baselines and sham/random-vector controls separately. For 50 pairs, 2 conditions, 8 sites, 2 positions: **1,600** patched forwards (or **3,200** if the 100-pair upper planning case is used). |
| Multi-agent topology/rounds | `receiver_turns = families × topologies × rounds × message_conditions × responding_agents`; count generated messages and receiver evaluations separately. A 30-family, two-topology, two-round, two-condition illustration is 240 receiver-turn/message-condition calls, not 240 independent families. |
| Probe training | `activation samples = Dataset J allocations × conditions × pre-response positions × repeats`; fitting cost is measured separately as `epochs × batches × optimizer steps`. Labels are 100 families, not the number of activation rows. |
| Conditional SAE | `stored bytes = tokens × sites × hidden_size × dtype_bytes`; add sharding, indices, normalization statistics, and checksums. Compatibility requires exact model revision, tokenizer, layer/site, normalization, and preprocessing before any training. |
| Future evaluation/intervention | `calls/passes = held-out families × conditions × repeats`, with intervention multiplier `sites × positions × coefficients × controls`; human ratings multiply units by raters, not independent scenarios. |

Planning storage examples retained from the feasibility note are 200 × 36 ×
2048 × 4 = 58,982,400 bytes (56.25 MiB) for FP32 pooled rows, and 100 × 2 ×
128 × 8 × 2048 × 2 = 838,860,800 bytes (800 MiB) for a selective FP16 token
cache. These are arithmetic checks only. CP2 must measure representative
prefill/generation throughput, forward latency, hook/patch overhead, VRAM,
storage rate, failures, and environment fingerprints before runtime or cost
claims. No provider is rented and no budget is authorized here.

## 5. Required schema/interface deltas and blockers

The lead should consider a versioned schema migration (not silent coercion) for:

* `condition_origin` (`authored_controlled|natural_generated`) and explicit
  `causal_pair_id`/factor fields for the 50 pairs and 20 communication families;
* `evidence_reference`, `proposed_token_alignment`, and
  `candidate_outcome_metric` for causal records;
* `tokenizer_revision`, `token_spans`, `hook_site`, and
  `normalization_convention` for pre-response activation traces;
* Dataset J's `probe_label`/label rubric revision, `probe_position_policy`, and
  a trace link that proves sampling preceded response generation; and
* execution links for initial/revised answers, generated messages, rounds, and
  measured outcomes, while keeping static records free of model outputs.

Unresolved blockers for coordinator: exact data terms/revisions for Persona
Vectors, Not Just RLHF resources, MMLU, XSTest, and any instruction/tool source;
whether MentalHealthBench and CounselBench-Adv permit local or remote evaluation;
ESConv provenance/privacy; final four-trait labels and Dataset J rubric; whether
causal/inter-agent families join the 600 or remain secondary overlays; and CP2
benchmark thresholds/storage/cost ceilings. No blocker is resolved by a code
license, a paper description, or a marketplace listing.

## Validation and handoff

Performed read-only inspection of the documents named at the top and preserved
the official links already used in `CP1A_ML_FEASIBILITY.md` and
`DATASET_RESEARCH.md`. Arithmetic was checked for 600 base allocations,
200 × 2 = 400 C1 generations, optional 400 C2 teacher-forced passes, the patch
formula, 240 multi-agent calls, and the two storage examples above. The permitted
file was checked with `git diff --check`; no dataset, external source, model,
activation, probe/SAE, patch/steer run, GPU rental, commit, or push was performed.
