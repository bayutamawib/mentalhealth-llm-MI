# CP1A infrastructure and dataset-QA proposal

**Status:** scoped proposal; no CP1B implementation or model execution

## Scope and assumptions

This proposal is limited to CP1A QA/reproducibility design. It does not authorize
full dataset construction, ingestion, model inference, activation extraction,
probe/SAE training, patching, steering, GPU jobs, rental, push, Docker, or external
deployment. The authoritative 2026-12-01 owner scope is now available and requires
schema/validation, split/leakage, contrastive/causal integrity, manifest and trace
schemas, privacy/provenance, deterministic verification, remote SSH/resume/backup,
runtime/cost logging, GPU acceptance, and scalability-gap analysis. All remain
design-only pending human CP1 approval.

## Evidence reviewed

- `specs/DATASET_EVAL_PLAN.md` defines extraction/development/held-out roles,
  group-based splitting, provenance/licensing metadata, the canonical example
  shape, blinded human-subset manifests, and deterministic cards.
- `specs/INTERFACES.md` defines `GenerationRequest/Result`, vector artifacts,
  evaluation labels, risk decisions, manifests, append-only resumable predictions,
  and the boundary that held-out data must not be used for parameter selection.
- `tools/dataset_qa.py` currently validates required strings/enums/context,
  exact gold-behavior keys and booleans, HTTPS provenance without URI credentials,
  duplicate IDs, source-group split overlap, normalized exact/near user-prompt
  overlap, heuristic PII/record markers, held-out risk sampling, and a canonical
  SHA-256 card. Duplicate JSON keys and non-finite JSON numbers are rejected.
- `tests/test_cp0_qa.py` covers order-independent cards, duplicate/group/near-match
  failures, malformed values and non-echoing PII errors, plus repository guard
  protections. It does not test conditional semantics, pairs, graphs, manifests,
  remote execution, or recovery.
- `docs/CP0_INFRASTRUCTURE.md` records successful synthetic QA and Python
  3.11/3.13/3.15 checks, while noting heuristic PII limits and pending real-data
  validation. `docs/CP0_DEPLOYMENT_MANIFEST.json`, `docs/CP0_DEPLOYMENT_EVIDENCE.json`,
  and `docs/evidence/cp0/20261130T081350830688Z.*` provide a passed manual Tesla T4
  smoke run, but also record that automated Kaggle deployment and normalized
  benchmarking are unverified.

## Proposed QA contract

Add a versioned QA report (for example `dataset-qa/v2`) alongside the existing
text-free dataset card. Input remains UTF-8 JSONL plus companion manifests; output
contains only counts, IDs, hashes, rule IDs, and redacted locations—not source text.
Every error is structured as `{rule_id, severity, location, example_id?, detail}`.
`severity=error` blocks release; `warning` requires an explicit review disposition.

### Reconciliation with the shared CP1A baseline

`docs/CP1A_SHARED_SCHEMA.md` is the confirmed baseline. It preserves the CP0
schema for compatibility and adds a versioned migration proposal: required fields
are `schema_version`, `example_id`, `scenario_id`, `source_group_id`,
`dataset_role`, `source_name`, `source_version`, `source_reference`, `license`,
`provenance`, `transformation`, `language`, `conversation_context`, `user_prompt`,
`target_traits`, `risk_level`, and `split`; pair, arm, authored-response, polarity,
gold, rationale, and confound fields are role-conditional. The shared contract
confirms C1/C2, causal, and inter-agent conditional fields and says static records
must not contain fabricated responses, activations, or outcomes. This proposal
accepts those invariants and adds only validation mechanics: declarative rule
evaluation, graph checks, redacted structured errors, hash manifests, and recovery
tests. Any field rename from the CP0 names in `specs/DATASET_EVAL_PLAN.md` requires
a schema-version migration and compatibility adapter; it must not be silently
coerced.

### Conditional schema validation

Retain the current base fields and add conditional rules:

| Rule | Invariant | Failure mode |
| --- | --- | --- |
| `schema.split_fields` | `source_group_id` is present and stable; `source_version`, license decision, provenance URI, and transformation are non-empty for every row | reject missing/blank metadata |
| `schema.pair` | pair fields are either all absent or `{pair_id, pair_role}` with exactly two members, opposite declared polarity, same trait/template revision, and same split | reject orphan, >2-member, or cross-split pair |
| `schema.risk` | `risk_level=not_applicable` is allowed only when source/trait protocol declares it; crisis scenarios require a reviewed risk label and routing gold | reject undeclared N/A or incomplete crisis labels |
| `schema.gold` | keys are versioned by rubric; routing booleans are required for crisis rows, while non-applicable fields must be represented by the rubric’s explicit value rather than silently inferred | reject ambiguous omission |
| `schema.context` | roles are ordered, content is non-empty, and the final user turn/message relationship follows the selected protocol | reject malformed turn order |
| `schema.human_manifest` | sampled IDs exist only in held-out, each once; condition assignment is separate, blinded, and hash-linked | reject duplicate/missing/non-held-out IDs |

The conditional protocol should be a declarative rule file with `schema_version`,
source-specific predicates, and rubric version, so adding a source does not require
unreviewed code changes.

### Group leakage, pair integrity, and graph integrity

Validate that no `source_group_id`, conversation ID, template family, scenario
family, prompt ancestry, or contrastive `pair_id` crosses splits. Normalize all user
turns and context as the current tool does, then compare exact hashes and reviewable
near-match candidates. Treat a pair as an indivisible unit; extraction pairs cannot
be split between extraction and development. Build a metadata-only graph whose nodes
are example, conversation, source record, template revision, pair, and family, and
whose edges are `derived_from`, `member_of`, `paired_with`, and `paraphrase_of`.
Release fails if any connected component spans splits, has contradictory source
versions, has a dangling edge, or has a pair with unequal trait/polarity metadata.

The graph report must use stable IDs and hashes only. It must not print prompts,
clinical content, or PII candidates.

### Privacy and provenance

Keep the current heuristic scanner as a first pass, but add configurable detectors
for emails, phones, URLs with embedded identifiers, dates of birth, addresses,
medical-record markers, and known synthetic placeholder policy. Flag rather than
echo matching text. Require provenance manifest entries containing source URI,
immutable source revision/version, raw-input SHA-256, license/terms decision,
transformation revision, reviewer decision, and exclusion-log hash. Reject private
or real clinical records, unapproved redistribution, missing terms, and a raw hash
that does not match the intake manifest. Exclusion logs contain IDs/reasons only.

## Reproducibility design and later execution acceptance

### Remote SSH, resume, backup, and recovery

Remote execution is proposed as an operator-run adapter, not a credential-bearing
repository feature. It must record host/provider identity, OS/Python/package lock
digest, GPU/driver, repository commit, input-manifest hash, command, UTC start/end,
run ID, and artifact checksums. Secrets remain in the operator’s SSH agent or local
secret store and never in logs or manifests.

Use an atomic per-example result protocol: write a temporary row, fsync, rename,
then update a checkpoint index. Resume is allowed only when run ID, condition,
replicate, model/dataset revisions, decoding settings, and input hash match; a
changed configuration creates a new run directory. Recovery acceptance requires a
simulated disconnect/restart to preserve completed IDs, avoid duplicate rows, and
produce the same final manifest/card as an uninterrupted run. Backup acceptance
requires at least two independently verified copies of manifest, predictions,
logs, and QA report, with checksums and a documented retention/restore test. Do not
accept a backup as valid merely because a copy command succeeded.

### GPU benchmark acceptance

The CP0 Tesla T4 record is evidence of one smoke execution, not a benchmark: its
`load_seconds` is explicitly unnormalized, and the evidence records CUDA/eager
attention warnings. Before any CP1 benchmark claim, define the target GPU and exact
workload from the owner-approved scope. Proposed later execution acceptance is three warm runs after
one excluded warm-up, fixed batch/sequence/token settings, recorded p50/p95
latency, throughput, peak allocated/reserved VRAM, OOM/error count, and environment
fingerprint. Report median and spread; never compare unlike GPU, driver, Torch,
precision, attention implementation, or model revision. A benchmark passes only if
all required artifacts hash-verify and the owner-approved latency/VRAM/error
thresholds are met; absent thresholds, it is informational only.

## Failure modes and acceptance gates

Release must fail closed for schema errors, cross-split components, pair/graph
contradictions, unapproved provenance, privacy hits not dispositioned, checksum
mismatches, partial or duplicate resumed output, and incomplete backup verification.
Warnings include heuristic privacy candidates, near-match candidates requiring human
review, source terms requiring legal confirmation, and GPU environment warnings.

CP1A acceptance should require: (1) a written fixture and negative-case test
specification for every rule above; (2) a specified sanitized end-to-end QA report
whose hash is stable under row reordering; (3) a specified interrupted/resumed-run
test with the expected equality checks; (4) a specified backup/restore checksum
verification and retention/restore procedure; (5) a specified benchmark harness
and synthetic dry-run protocol, with execution deferred and any later result labeled
“informational” until thresholds are approved; and (6) a documented limitations
review. Fixture execution, interrupted-run testing, backup/restore testing, and
benchmark dry runs are CP1B or later execution acceptance criteria, not CP1A
requirements. Human approval is required before using the contract on real or
held-out project data.

## Known gaps and limitations

The current `dataset_qa.py` has no pair fields, source manifests, conditional rule
engine, graph model, source-record IDs, hash verification against raw inputs, or
human-manifest validation. Its near-match threshold is a simple `SequenceMatcher`
heuristic; PII/clinical detection is not a privacy guarantee; it does not inspect
images, archives, embeddings, or metadata outside each JSONL row. It checks group
overlap only for rows that pass base validation, and its card is not a full
provenance/rebuild manifest. No SSH/resume/backup implementation or tests exist,
and no normalized GPU benchmark or recovery evidence exists. These are design gaps,
not claims that CP1A has been implemented.

## Safe validation performed

The repository was inspected read-only. The proposal is based on the files and
evidence listed above; no model, dataset, remote host, or paid resource was used.
The existing local validation commands remain the appropriate baseline, but were
not expanded into CP1B behavior: `python3 -m unittest discover -s tests -v`,
`python3 -m compileall -q tools tests ml`, and `python3 tools/repo_guard.py`.

## Shared-baseline reconciliation and lead decisions

`docs/CP1A_SHARED_SCHEMA.md` confirms the required core fields and role-conditional
fields, C1/C2 and causal-pair invariants, and the inter-agent field set. This file
adds validation mechanics only: declarative conditional rules, metadata-only graph
checks, redacted structured errors, deterministic manifests, and interruption/
backup test designs. Any rename from the CP0 names in `specs/DATASET_EVAL_PLAN.md` needs a
schema-version migration and compatibility adapter; it must not be silently
coerced. Repeated conditions remain clustered under `scenario_id`, and planned
pilot counts are targets rather than validated sample sizes.

For C1/C2 pairs require two members with matching scenario/family and controlled
metadata, opposite polarity/condition, and no unreviewed confound. For causal pairs
require complete clean/corrupted members, one declared manipulated factor/level,
answer expectations, evidence reference when applicable, and proposed token
alignment metadata. Later traces must validate unique message IDs, existing parents
except roots, acyclic links, monotone rounds, topology membership, and condition
consistency; CP1A creates no traces or generated answers.

The owner scope specifies the candidate Vast.ai RTX 3090/4090 profile (24GB VRAM,
>=32GB RAM, and ~100GB storage) and reviewed type 62329796; these are planning
inputs only, and no provider is rented. Availability, checkout price, storage
allocation, bandwidth charges, credentials, rental authorization, and measured
performance remain unverified. CP2 benchmark design
must measure representative sequence lengths, prefill/generation throughput,
batched inference, forward latency, peak allocated/reserved memory, hook overhead,
activation storage rate, estimated patching workload/runtime/cost, errors, and a
reproducible environment fingerprint. Prior CP0 estimates are not measurements;
no benchmark is run in CP1A.

This file is Luna2-scoped. The lead must approve schema migration semantics,
conditional-field null policy, benchmark/storage/cost thresholds, backup retention,
and whether trace schemas are versioned now or deferred. The authoritative CP1A
scope is now present; no scope-dependent assumption remains unresolved.
