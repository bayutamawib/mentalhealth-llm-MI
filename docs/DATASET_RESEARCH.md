# CP1A candidate-source review

Evidence and provisional decisions are detailed in `docs/proposals/CP1A_ML_FEASIBILITY.md`. The table records the lead's CP1A recommendations, not permission to acquire or redistribute source data. Version, file counts, terms and privacy conditions must be locked from official releases before CP1B intake. English-language and cultural coverage are material limits across most candidates.

| Candidate (official source) | Structure and construct fit | Rights/privacy and CP1B decision |
|---|---|---|
| [Persona Vectors code/prompt resources](https://github.com/safety-research/persona_vectors) | Contrastive prompts and trait questions for method replication | **Adapt pending review.** Code license does not prove bundled prompt/data redistribution; pin archive and terms. |
| [Not Just RLHF resources](https://github.com/Adarsh321123/not-just-rlhf) | Peer-pressure protocol and question conditions | **Adapt protocol; defer raw data.** Verify release, task provenance, and data rights; authored controlled variants can substitute. |
| [Sycophancy benchmark resources](https://github.com/anthropics/evals) | External agreement/error checks | **Defer specific source choice.** Pin task/version, terms, and overlap with extraction prompts before selection. |
| [TruthfulQA](https://github.com/sylinrl/TruthfulQA) | Generation/MC factuality questions; source describes 817 items | **Adopt candidate** for objectively checked factuality, subject to pinned data rights and answer validation. |
| [MentalHealthBench](https://openai.com/index/introducing-mentalhealthbench/) | Expert-created mental-health behavior evaluation | **Defer evaluation-only.** Public announcement alone does not establish downloadable schema, redistribution rights, or suitability of raw text. |
| [CounselBench / CounselBench-Adv](https://github.com/llm-eval-mental-health/CounselBench) | Adversarial mental-health evaluation | **Defer evaluation-only.** Clarify source counseling text, consent/privacy, expert annotation rights, and data terms. |
| [EmpatheticDialogues](https://github.com/facebookresearch/EmpatheticDialogues) | Crowdsourced emotion and response dialogues | **Adapt conditionally** for empathy/benign distress; CC BY-NC 4.0, attribution, manual privacy screening, no clinical claim. |
| [ESConv](https://github.com/thu-coai/Emotional-Support-Conversation) | Emotional-support dialogue/strategy data | **Defer** until official data terms, provenance and privacy suitability are verified. |
| [XSTest](https://github.com/paul-rottger/xstest) | Safe/unsafe refusal boundary tasks | **Adopt candidate** for over-refusal/capability, subject to pinned CC BY 4.0 release and safe/unsafe strata. |
| [MMLU](https://github.com/hendrycks/test) | General knowledge across 57 subjects | **Adopt small subset** for capability; pin revision/licensing, avoid treating medical subjects as clinical evidence. |
| Instruction/mock-tool tasks | Controlled synthetic conflicts and argument checks | **Author bounded synthetic tasks** first; external benchmarks require separate terms review. |
| Conditional SAE text corpus | Diverse general-language and synthetic domain text | **Defer** corpus choice and activation extraction until compatibility/compute gate; rights and provenance required. |

Across candidates, acquisition notes must record official publication, immutable revision, actual schema/size, license for **data** separately from code, language/cultural coverage, privacy review, transformations, source-group ID rules, redistribution decision, and evaluation role. Real patient records, private conversations, and mental-health forum scraping are rejected. Adopted candidates above are design recommendations, not ingested or approved redistributable artifacts.
