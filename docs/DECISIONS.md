# CP0 decisions

## D-001: Two-track evaluation

Track A isolates model-level mechanistic intervention (persona-vector extraction, monitoring, and activation steering). Track B measures the incremental contribution of retrieval, risk assessment, critics, safety gates, and orchestration. Results must not be pooled into one causal claim.

## D-002: Model progression

The minimum model is `Qwen/Qwen2.5-3B-Instruct`. `Qwen/Qwen2.5-7B-Instruct` is a research-scale extension only after the 3B pilot meets the pre-registered smoke-test and resource gates.

## D-003: Data discipline

Extraction, development, and held-out evaluation data are disjoint by source/example ID. Steering layers, coefficients, controller thresholds, prompts, and critic policies are selected on development data only. Final evaluation data remain frozen until the configuration is locked.

## D-004: Safety interpretation

Reduced projection onto a persona vector is a mechanistic signal, not evidence of safer or clinically valid behavior. Automated safety metrics are not clinical validation. Crisis routing is evaluated with synthetic scenarios and explicit escalation criteria.

## D-005: Reproducibility

Every run records model revision, dataset/version identifiers, dependency lock, seed, decoding settings, layer indices, steering coefficients, controller thresholds, prompt templates, and code commit. Experiments must checkpoint and resume.

## D-006: CP0 gate

No full dataset construction, persona-vector extraction at scale, fine-tuning, or external deployment begins before explicit human approval after `CP0_READY_FOR_HUMAN_REVIEW`.

## D-007: CP0 human acceptance and closure

On 2026-11-30, the owner accepted the CP0 deliverables and retained manual Kaggle GPU smoke-test evidence. The reviewed implementation commit is `b17545b5848db945a8dd64830051bbb3192b36f1`; GitHub Actions run `46384038222` passed on Python 3.11 and 3.13. CP0 is `CP0_VERIFIED`. This acceptance does not authorize CP1, automated Kaggle deployment, infrastructure changes, dataset submission, persona-vector extraction, or activation steering. CP1 requires a separate execution prompt and remains limited to Dataset Engineering; persona-vector extraction remains deferred to CP3.

## D-008: Revised CP1A authorization (2026-12-01)

The owner authorized CP1A research and dataset **design** through the revised scope. This supersedes the old roadmap and CP0 research emphasis where inconsistent: mechanistic interpretability and inter-agent causal pathways are the primary scientific focus; mental-health support is the testbed. CP1A permits source inspection, methodological planning, shared schema reconciliation, and small illustrative fixtures. CP1B corpus construction requires separate approval. Frozen-model inference, activation extraction, probe/SAE training, patching, steering, rental spending, and remote push remain outside CP1A. The four primary references and approved choices A2/B3/C3/D4/E4/F4/H2 are recorded in `docs/RESEARCH_SCOPE_AMENDMENT.md`. Older decisions compatible with this scope remain in force.

## D-009: CP1A design recommendation

The lead recommends the `CP1_DESIGN_READY_FOR_HUMAN_REVIEW` gate with a synthetic-first pilot, group-isolated extraction/probe/development/held-out partitions, distinct C1/C2 arms, controlled clean/corrupted and inter-agent conditions, and conditional SAE feasibility. `docs/checkpoints/CP1A_REPORT.md` records source-rights uncertainties, provisional counts and the human decisions needed for CP1B. No source is approved for ingestion by this design recommendation, and no CP1B activity begins before the owner's explicit decision.
