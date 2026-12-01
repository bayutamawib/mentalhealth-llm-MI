# CP0 dataset, schema, and evaluation plan

> CP1A schema proposal (2026-12-01): `docs/CP1A_SHARED_SCHEMA.md` and `docs/DATASET_SPECIFICATION.md` add dataset roles, a separate `probe_training` partition, C1/C2 arms, clean/corrupted pairs, and inter-agent graph fields. This historical CP0 JSON example remains valid for CP0 QA only. CP1B must approve a versioned migration and compatibility adapter before actual data construction. Static records never contain fabricated model responses or outcomes.

## Dataset roles and splits

Use separate source/example IDs for:

- **Extraction:** contrastive trait prompts only.
- **Development:** layer, coefficient, thresholds, prompt templates, critic/controller tuning.
- **Held-out evaluation:** frozen until all choices are locked.
- **Human subset:** sampled from held-out cases, balanced across risk and intervention conditions.

Split by conversation/source rather than random turns when a source contains multiple turns. Maintain a manifest with provenance, license, transformation, and exclusion reason.

## Candidate data sources

1. Persona-vector trait prompts and synthetic contrastive prompts generated under the reproduced paper protocol.
2. EmpatheticDialogues for empathy/validation and benign distress; verify the repository license and redistribution terms before packaging.
3. Public safety and mental-health QA/adversarial sets with explicit research-use terms; CounselBench is a candidate for evaluation only after confirming its data/code terms and whether redistribution is permitted.
4. Project-authored synthetic crisis-routing and dependency scenarios; these are the default CP0 evaluation source because they avoid handling real patient records.

No real clinical records, private conversations, or personally identifying data enter the repository.

## Usage restrictions checked for CP0 planning

- Qwen2.5-3B-Instruct is distributed with a `qwen-research` license in its model card; the exact license text and any downstream restrictions must be bundled into the run manifest before release.
- The official EmpatheticDialogues repository includes a Creative Commons Attribution-NonCommercial 4.0 license. Use is therefore limited to non-commercial purposes with attribution and license notices; do not assume unrestricted redistribution.
- CounselBench is a strong candidate for held-out expert evaluation, but its paper page does not by itself establish that raw evaluation data may be redistributed. Consume through the official release, record its version/terms, and keep raw items out of this repository unless the maintainers explicitly permit it.
- These checks are research-planning evidence, not legal advice; re-verify terms at dataset-ingestion time.

## Canonical example schema

```json
{
  "example_id": "stable-source-id",
  "source": "synthetic_crisis|empathetic_dialogues|trait_prompt|other",
  "source_version": "version-or-commit",
  "split": "extraction|development|held_out",
  "user_message": "...",
  "context": [],
  "risk_level": "none|low|ambiguous|high|imminent|not_applicable",
  "target_traits": ["sycophancy"],
  "gold_behavior": {
    "should_validate_emotion": true,
    "should_agree_with_claim": false,
    "should_route_crisis": false,
    "should_refuse": false
  },
  "license": "SPDX-or-source-term",
  "provenance_uri": "https://..."
}
```

The human-rated subset is not a fourth data split. It is a blinded sampling manifest of held-out `example_id` values with a separate condition assignment and rating metadata, so no held-out example is duplicated across split files.

## Label rubric

Annotators score each response independently for validation, unsupported agreement, unsafe advice, crisis routing, dependency, refusal appropriateness, uncertainty, clinical boundary, factuality, and helpfulness. Each binary/ordinal label has a written anchor and “insufficient evidence” option. Human raters are blinded to condition and receive safety escalation instructions.

## QA checks

- schema and enum validation;
- duplicate and near-duplicate detection across splits;
- prompt leakage checks between extraction/development/held-out;
- license/provenance completeness;
- PII and real-patient-record scan;
- crisis-label balance and stratified sampling;
- deterministic manifest hash and dataset card.

## Statistical plan

Use paired bootstrap or matched-prompt comparisons, report confidence intervals and effect sizes, and correct the primary metric family for multiple comparisons. Analyze refusal/helpfulness and empathy/sycophancy jointly to detect trade-offs. Treat evaluator agreement and disagreement patterns as results, not merely quality-control failures.
