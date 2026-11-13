# Decisions

All decisions below were made on 2026-11-13.

| ID | Choice and reason |
| --- | --- |
| D1 | Keep exactly one core question. Treat memory, coordination, changing information, and verification as interacting dimensions of project efficiency, not separate research programs. |
| D2 | Optimize for the part-time owner's total effort at a fixed acceptance standard. Generation speed, token savings, and elapsed time are useful diagnostics but cannot replace the chosen outcome. |
| D3 | Produce a bounded state-of-the-art review only. Do not implement a POC, select a paid product, run a new agent benchmark, or draft the eventual paper. |
| D4 | Use primary research and original technical accounts. Retain 16 sources: three A, ten B, and three C. No D source supports a synthesis claim. Rejected discovery leads remain in the search log, not the retained-source register. |
| D5 | Grade publication type separately from confidence and commercial involvement. Explicitly label vendor-authored and vendor-affiliated work, including preprints. Treat engineering accounts as candidate mechanisms rather than independent productivity estimates. |
| D6 | Read the latest verified versions where revisions matter: context-files v3 and scaling v3. Use the published teammate article rather than the older working-paper sample summary. Preserve dated conflicting findings and explain differences in population, intervention, and endpoint. |
| D7 | Conservatively classify the analyzed MemoryArena v2 as B: an ICML publication record exists, but the full text read is a later arXiv revision. The proceedings PDF could not be fetched. Do not imply an unavailable PDF was read. |
| D8 | Record access dates explicitly when an exact publication day was not established. Do not infer a day from a conference year, search-engine relative date, or upload-directory month. |
| D9 | Include evidence outside software: the P&G collaboration study and retailer scaffolding study. Their workshop settings still do not establish effectiveness for long-running autonomous projects. |
| D10 | Separate source observations from synthesis inferences and proposed policy. In particular, authority-sensitive conflict resolution and the minimal owner workflow are hypotheses, not reported experimental findings. |
| D11 | Retain both favorable and adverse evidence on structure. Context-file results limit claims about adding instructions; MemoryArena limits universal claims for external memory; coordination studies limit claims for more agents. |
| D12 | Use measurable hypotheses with explicit comparators. Percentage thresholds are proposed practical targets; their values are not borrowed from unrelated benchmark effects. No power calculation or test has been performed. |
| D13 | Stop discovery after covering productivity, temporal memory, project continuation, context overhead, coordination, and acceptance with primary sources, including recent contrary evidence. This is a purposive review, not a systematic exhaustive survey; indexing, English-language selection, and publication bias limit coverage. |
| D14 | Work only within this folder and the public web. Do not read other local folders or connected private sources. No sub-agents were needed. |

## Evidence-handling notes

The retained corpus contains no direct test of the entire proposed workflow for one part-time owner. Accordingly, the review claims converging reasons to test components, not proof of an optimal method. No pooled effect size or cross-benchmark product ranking is calculated.

Search snippets contained older summaries of revised papers. The source register identifies the exact primary versions used. RealMem's prose and Table 2 do not consistently identify the same best generation method, so this review uses its design and limitations rather than a product ranking. CompactionBench's main table has different winners for cost, speed, and accuracy; the review preserves that trade-off rather than repeating an unqualified headline.

The search log includes all 15 submitted web discovery queries, six targeted source-text searches, and the two initial workspace file searches. Direct opens/clicks are reading operations rather than new discovery queries; the reading audit records their retained outcomes. One batched reading request failed and was retried in smaller batches. No conclusion depends on the failed response.

## Completion checks

Local structural validation passed on 2026-11-13: all six requested files are present and nonempty; the framing declares exactly one core question; all 16 source rows have the required columns, valid levels, dates, URLs, and `read = yes`; every synthesis citation resolves; the core synthesis includes A/B evidence; all five hypotheses are separately identified and cited; the README ends with the hypotheses; and all 23 search-log rows have dates and dispositions. UTF-8 text checks also passed.

Claim support, numerical comparators, vendor labels, and the distinction between evidence and proposals were reviewed manually. A citation-presence script cannot establish factual entailment. The external checker mentioned in the brief is not present in this folder and was not run; the reported pass refers to these local checks.
