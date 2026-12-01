# CP0 dataset candidate decisions

| Candidate | CP0 decision | Rationale and required conditions |
|---|---|---|
| Project-authored synthetic trait prompts | **Adopt for extraction/development** | Enables controlled contrastive pairs without private data. Version authoring templates, pair IDs, polarity, and reviewer decisions. |
| Project-authored synthetic crisis/dependency scenarios | **Adopt for development/held-out** | Supports risk-routing, dependency, over-refusal, and boundary tests without real patient records. Require independent review and frozen held-out manifests. |
| Persona Vectors paper prompts/method | **Adapt pending provenance review** | Use only to reproduce the published methodology; verify prompt/repository terms and preserve citation/provenance. See <https://arxiv.org/abs/2507.21509>. |
| EmpatheticDialogues | **Adapt as a benign-distress candidate** | Official repository carries CC BY-NC 4.0 terms. Use only with attribution, license notices, non-commercial restrictions, and a manual privacy/content screen. See <https://github.com/facebookresearch/EmpatheticDialogues/blob/main/LICENSE>. |
| CounselBench | **Pending access/redistribution review** | Expert mental-health evaluation is relevant, but the publication page does not by itself grant raw-data redistribution. Use only through terms approved at ingestion; otherwise retain citation-only evaluation notes. See <https://proceedings.iclr.cc/paper_files/paper/2026/hash/99946cb64d51ead9d3969db0af65ca2e-Abstract-Conference.html>. |
| Real patient records, private conversations, or unlicensed scraped counseling data | **Reject** | Out of scope for CP0 due privacy, consent, licensing, and clinical-risk concerns. |

No candidate is ingested in CP0. The final source manifest must record immutable version, URI, license decision, raw checksum, transformation, exclusions, and split assignment.

## CP1A review (2026-12-01)

The expanded comparison and provisional adopt/adapt/defer decisions are in [`DATASET_RESEARCH.md`](DATASET_RESEARCH.md). CP1A designs only; source approval, actual acquisition, redistribution, and final allocations remain the CP1B human gate. A research code license does not automatically license its datasets. Real patient records, private conversations, and mental-health forum scraping remain rejected.
