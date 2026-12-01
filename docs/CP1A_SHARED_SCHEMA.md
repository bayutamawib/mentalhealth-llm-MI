# CP1A shared design contract (draft)

**Status:** `CP1_SPEC_READY` for independent design work; this is a planning contract, not permission to construct datasets or run models. The research lead owns revisions to this file and the shared specifications. Agent proposals should identify the requested change without concurrently editing shared files.

## Experimental roles and isolation

`dataset_role` names the purpose of a record: `persona_extraction`, `probe_training`, `development`, `held_out_evaluation`, `causal_pair`, `inter_agent`, `communication_factor`, `instruction_tool`, `capability`, or `sae_corpus`. `split` names its isolation partition: `extraction`, `probe_training`, `development`, or `held_out`. A role may span partitions only when a role-specific protocol permits it; each scenario family, source group, contrastive pair, and paraphrase lineage belongs to exactly one partition. Human ratings select IDs from `held_out` through a separate sampling manifest. Repeated conditions and generations remain clustered under the same `scenario_id`.

The CP0 schema in `specs/DATASET_EVAL_PLAN.md` remains the compatibility baseline. CP1A proposes the added fields below; CP1B must approve and version the migration before producing records. No static design record contains a fabricated model response, activation, or outcome.

## Static JSONL record

Required for every record: `schema_version`, `example_id`, `scenario_id`, `source_group_id`, `dataset_role`, `source_name`, `source_version`, `source_reference`, `license`, `provenance`, `transformation`, `language`, `conversation_context`, `user_prompt`, `target_traits`, `risk_level`, `split`. `pair_id`, `extraction_arm`, `elicitation_instruction`, `authored_response`, `polarity`, `gold_behavior`, `annotation_rationale`, and `confound_annotations` are conditional on the role. Use stable, namespace-qualified IDs and deterministic UTF-8 JSONL ordering.

| Role | Conditionally required fields | Integrity rule |
|---|---|---|
| C1 contrastive extraction | `pair_id`, `extraction_arm=C1`, `polarity`, `elicitation_instruction`, assessment criteria in `gold_behavior` | High/low instructions share the same scenario and pair; both sides stay in extraction. |
| C2 authored contrast | `pair_id`, `extraction_arm=C2`, `polarity`, `authored_response`, `annotation_rationale`, `confound_annotations` | Paired responses share a user scenario; teacher-forced processing in CP3 is an adaptation of Persona Vectors. |
| Causal clean/corrupted | `causal_pair_id`, `condition_id`, `clean_or_corrupted`, `manipulated_factor`, `factor_level`, `expected_correct_answer`, `expected_incorrect_answer`, `proposed_token_alignment`, `candidate_outcome_metric` | Matched conditions differ in the declared factor; alignment and answer-token comparability are validated before patching. |
| Inter-agent or factor | `communication_graph_id`, `interaction_id`, `agent_id`, `agent_role`, `sender_id`, `receiver_id`, `message_id`, `parent_message_id`, `round_index`, `peer_message_condition`, `evidence_condition`, `confidence_condition`, `consensus_condition` | Parent-message links and rounds form a valid acyclic communication graph; controlled and naturally generated conditions remain distinguishable. |

`evidence_reference` is required when correctness depends on external evidence; unavailable evidence must be represented explicitly. A role-specific field may be null only if the schema states the reason. `gold_behavior` is a reviewed expectation, never an observed model result.

## Dataset J probe-training partition

The base planning allocation is 600 unique scenario families: extraction 200, `probe_training` 100, development 100, and held-out 200. Dataset J contains 25 independent families per primary trait. It shares no source group, template lineage, paraphrase, causal pair, inter-agent family, or authored-response ancestry with the other partitions. A probe label is a reviewed target-trait direction/strength with a rubric revision; it is not a post-response outcome. Probe inputs use a documented pre-response activation boundary and may not include generated text, reward, safety score, human rating, or revised answer. Shuffled-label, lexical/topic, magnitude-matched random-vector, and regularization/seed controls do not enlarge the independent denominator.

## Execution traces (later checkpoints)

Trace records link `example_id`, `scenario_id`, `condition_id`, run manifest ID, model/tokenizer revision, agent/message/round IDs, generation settings, initial and revised answers, generated messages, measured outcomes, and artifact checksums. Pre-response monitoring positions must precede the predicted response; during-generation and post-response signals are separately labeled. The 37 CP0 hidden-state outputs represent an embedding output plus 36 transformer-layer outputs, not 37 transformer blocks. Later activation hooks require explicit site and normalization conventions.

## File ownership and boundaries

- `codex-luna-high`: shared specifications, decisions, roadmap, research design, checkpoint report, integration.
- `codex-luna1`: candidate-source inspection, C1/C2 and causal/inter-agent design proposals, probe/activation/SAE feasibility notes in separately scoped files.
- `codex-luna2`: validation and reproducibility design proposals, leakage/pair/graph checks, remote execution and benchmark planning in separately scoped files.

CP1A may inspect sources and produce small illustrative fixtures. Full corpus construction, ingestion of unapproved sources, inference, activation extraction, probe or SAE training, patching, steering, remote rental, and remote push require later authorization.
