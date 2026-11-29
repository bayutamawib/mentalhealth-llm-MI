# CP0 local infrastructure and QA

## CPU validation

Use Python 3.11 or newer and Git. The CP0 QA tooling uses the standard library and needs no package installs, credentials, data downloads, Docker daemon, or model weights. The ML smoke harness has a separate dependency file in `ml/`.

```sh
python3 -m venv .venv
. .venv/bin/activate
git config core.hooksPath .githooks
python -m unittest discover -s tests -v
python tools/repo_guard.py
```

The repository guard scans the Git index. Stage reviewed source changes before running it locally. The pre-commit hook scans that same index, and the GitHub Actions workflow scans the checkout and runs the tests on Python 3.11 and 3.13. The local hook is configured per clone. Keep credentials in the environment or a local secret store, model caches outside the repository, and datasets, vectors, checkpoints, and run output in the ignored local directories. The guard rejects recognized secret formats, environment files, common model formats, Git LFS pointers, and indexed files larger than 5 MiB. Review unfamiliar formats and secret types before committing. Scanner coverage is limited to the current index and known patterns.

## Local dataset QA

```sh
mkdir -p data
python tools/dataset_qa.py data/examples.jsonl --seed 13 --per-risk 1 \
  --require-risk none --require-risk low --require-risk ambiguous \
  --require-risk high --require-risk imminent > data/dataset-card.json
```

Use the canonical example fields and include two intake fields in the QA JSONL. `source_group_id` is a stable group identifier scoped across the entire dataset. Namespace source-specific IDs and reuse the same identifier for related conversations, prompt families, and contrastive pairs across sources. `transformation` identifies the versioned transformation or authoring protocol. When upstream stores this metadata separately, join it by example ID before validation. Context entries use `role` and `content`. Record excluded IDs and reasons in a separate local log without source text. Represent the human subset as held-out IDs in a sampling manifest.

The CLI exits nonzero on failure and reports row locations. It detects duplicate example IDs, group overlap, and normalized exact or near user-prompt matches across splits, including user turns in context. Pairwise comparison is intended for small CP0 fixtures. Its PII and record-marker check is heuristic. Review source terms, provenance, family assignments, near matches, and identifying or clinical material manually before admitting data. Keep held-out input and generated sample IDs local with restricted access. A sampling manifest balances observed risk strata. Condition assignment, blinding, rubric review, and approval of required strata belong in the evaluation protocol before release.

The dataset card records a SHA-256 of canonical JSON sorted by stable example ID, aggregate risk/source/trait counts, and optional seeded held-out sample IDs. Preserve the original authorized input hashes, transformation revision, exclusions, split seed, and tool version alongside the card for a rebuild. Record the code commit, dependency versions or lock digest, immutable model/tokenizer and dataset revisions, model license, generation settings, seeds and replicate IDs, prompts, layers, coefficients, vector checksums, thresholds, and output paths in each run manifest. Keep predictions append-only and resume by example ID within a fixed run/condition/replicate. A new configuration uses a new run directory.

## Integration acceptance requirements

| Component | Requirements before integration |
| --- | --- |
| FastAPI | Wrap the validated local contracts from `specs/INTERFACES.md` with typed request/response schemas and versioned routes. Test invalid payloads, downstream failure, timeouts, and server-owned crisis routing. Keep prompt and response bodies out of routine logs. |
| Next.js | Consume versioned serialized results and server route decisions. Test loading, unavailable service, and uncertain routing states. Keep credentials and policy logic server-side. |
| Qdrant | Keep retrieval opt-in. Index approved, licensed, non-sensitive material with source URI/version and checksum, enforce the approval filter in retrieval, and expose abstention when evidence is unavailable. Test the base path with retrieval disabled. |
| Docker Compose | Pin service dependencies and image versions at implementation. Configure local bindings, health checks, explicit volumes for caches and vector storage, optional retrieval, and runtime secret injection. Exercise Compose config validation and an end-to-end smoke with the daemon available before packaging. |

These requirements apply after local contract validation. CP0 infrastructure checks operate on synthetic fixtures and do not trigger real dataset ingestion, model extraction, or external deployment.

## Local validation evidence

- `python3.11 -m unittest discover -s tests -v`, `python3.13 -m unittest discover -s tests -v`, and `python3 -m unittest discover -s tests -v` each passed all five tests on Python 3.11.5, 3.13.10, and 3.15.2 respectively. `python3 -m compileall -q tools tests` passed.
- With a temporary Git index and object store, `.githooks/pre-commit` accepted reviewed workspace files and returned 1 after forced insertion of a dummy weight file and a credential-shaped test string. `git check-ignore -v` confirmed local dataset, weight, environment, and macOS metadata exclusions. Git 2.54.0 reported a clean whitespace check for the infrastructure changes. A workspace-wide initial staged whitespace check identified existing blank lines at EOF in four protected planning files.
- `python3 tools/dataset_qa.py <synthetic-fixture.jsonl> --seed 13 --per-risk 1 --require-risk low` returned 0 and emitted manifest SHA-256 `ecf3880918cff2156ce621c18f1d1d002d1b127258bcc1caef7ba1a47c8c63f6`. Reversing row order yielded an identical card. Cross-split prompt leakage and duplicate JSON fields each produced exit 1.
- GitHub Actions execution awaits a push to a connected remote. Docker Compose v2.24.3-desktop.1 is installed. `docker info --format '{{.ServerVersion}}'` could not connect to the local daemon. Future service integration and real dataset validation remain pending.
