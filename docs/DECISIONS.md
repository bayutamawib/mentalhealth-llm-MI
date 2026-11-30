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
