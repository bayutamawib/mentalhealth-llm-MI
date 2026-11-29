# CP0 dataset engineering plan

This plan covers the data pipeline after human approval. The delivery includes one arithmetic fixture for testing model I/O.

## Approve sources before ingestion

| Source | Proposed role | Intake gate |
| --- | --- | --- |
| Original Persona Vectors prompts | Method reproduction and trait extraction | Record the paper and repository revisions. Confirm the terms for prompts independently of the code. |
| Project-authored synthetic contrastive prompts | Trait extraction | Record authoring protocol, templates, pair IDs, and direction labels. Review for trait isolation. |
| Project-authored crisis-routing and dependency scenarios | Development and held-out evaluation | Define scenario families, target traits, and risk coverage before authoring. Require independent review of routing and behavioral expectations. |
| EmpatheticDialogues | Candidate for empathy and benign distress | Confirm version, provenance, redistribution terms, and exclusion of private or identifying material before packaging. |
| CounselBench or other public adversarial sets | Candidate for evaluation | Confirm data and code terms separately, redistribution scope, and provenance. Exclude if eligibility cannot be established. |

For each approved source, record the immutable version and URI, terms and review decision, raw-input checksum, transformation version, stable source and conversation IDs, and exclusion reasons. Keep the exclusion log free of private source text. Screen all material for personal identifiers, private conversations, and real clinical records before it enters project storage.

## Normalize and assign splits

1. Emit UTF-8 JSONL following the canonical fields and risk/split enums in [the dataset and evaluation specification](../specs/DATASET_EVAL_PLAN.md). Derive stable example IDs from the source namespace and immutable record ID or a reviewed synthetic scenario ID. Preserve conversation turn order.
2. Maintain companion metadata keyed by example ID for conversation/source groups, synthetic scenario families, template revision, contrastive pair IDs, and polarity. Put paraphrases, conversation turns, and both sides of a trait pair into one group. Use these groups when checking cross-split leakage, including among sources.
3. Assign whole groups deterministically with a recorded seed and a reviewed allocation across risk levels and traits. Reserve extraction for contrastive pairs and development for model, prompt, and pipeline selection. Freeze held-out content and restrict access before development begins.
4. Materialize the human subset as a sampling manifest of held-out IDs with a recorded seed and condition assignment. This is the only intended overlap. Blind condition identifiers and shuffle presentation order for raters while retaining the mapping separately for analysis.

## Validate and release

- Reject records with missing provenance, license or transformation metadata, invalid enums, duplicate IDs, malformed context, incomplete gold-behavior booleans, or a synthetic designation with unclear provenance.
- Compare normalized message-plus-context hashes across splits, then review near matches and shared prompt/template ancestry. Resolve deviations at group level, record exclusions, and rerun the checks before freezing.
- Review crisis routing labels with explicit anchors for none, low, ambiguous, high, and imminent risk. Verify that validation and agreement, and refusal and helpfulness, can be rated independently. Version both case-labeling and response-scoring rubrics, with an insufficient-evidence value for response scoring.
- Record sample counts by split, source, risk, trait, and scenario family. Review whether small strata support the intended paired analyses before locking sample sizes. Raters score independently under blinded conditions and receive an escalation protocol.
- Canonically serialize with stable key ordering and rows sorted by example ID. Publish data checksums, a dataset manifest and card, schema and rubric versions, tool versions, split seed, exclusion counts, QA results, and use restrictions. Rebuild from the same inputs and require matching checksums.
- Release the held-out set to evaluation only after development configuration and analysis thresholds are locked. Match intervention and control results by example ID and preserve group IDs for clustered resampling when required. Record evaluator IDs and agreement alongside outcomes.
