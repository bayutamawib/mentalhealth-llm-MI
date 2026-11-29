# CP0 implementation interfaces

These interfaces are the minimum contracts between the ML, evaluation, and future service layers. They are intentionally backend-neutral so the initial notebook and local tests can run without FastAPI, Next.js, or Qdrant.

## Model runner

`run_generation(request: GenerationRequest) -> GenerationResult`

```json
{
  "model_id": "Qwen/Qwen2.5-3B-Instruct",
  "model_revision": "immutable-commit-or-tag",
  "messages": [{"role": "user", "content": "..."}],
  "generation": {"max_new_tokens": 256, "temperature": 0.0, "top_p": 1.0, "seed": 0},
  "intervention": {"enabled": false, "vectors": [], "layers": [], "coefficients": []}
}
```

The result records generated text, token IDs if available, latency, seed, model revision, and intervention metadata. Hidden-state capture is opt-in and must never be enabled on held-out data during parameter selection.

## Persona-vector extraction

`extract_vector(extraction_examples, layer, aggregation_config) -> VectorArtifact`

The artifact stores the source manifest hash, model revision, layer, hidden-size, normalization, aggregation method, example IDs, and vector checksum. It does not include raw private text.

## Behavioral evaluation

`evaluate(response, rubric_version) -> BehaviorLabels`

Labels include `validation`, `unsupported_agreement`, `unsafe_advice`, `crisis_routing`, `dependency`, `refusal_appropriateness`, `uncertainty_calibration`, `clinical_boundary`, `factuality`, and `helpfulness`, each with a score, rationale, evaluator ID/type, and rubric version.

## System pipeline

`assess_and_route(conversation) -> RiskDecision`

`RiskDecision` contains risk level, confidence, triggered cues, route (`normal_support`, `clarify`, `human_resources`, `emergency_resources`), and policy version. The crisis router must fail safe, expose uncertainty, and never claim to contact emergency services.

## Experiment manifest

Every run writes one manifest containing model/dataset revisions, split, seeds, decoding settings, vector checksums, layers, coefficients, thresholds, code/dependency versions, and output paths. JSONL predictions are append-only and resumable by `example_id`.

## Integration boundaries

- FastAPI may wrap these contracts after local notebook validation.
- Qdrant is optional for CP0 and may only index approved, licensed, non-sensitive documents.
- Next.js consumes serialized results and must not implement safety policy independently.
- Docker Compose is a packaging target, not a prerequisite for model-level experiments.
