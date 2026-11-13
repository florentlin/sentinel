# RQ3 research notes

Read/access date and cutoff: 2026-11-13. The retained ledger contains 13 distinct substantive sources: five A, six B and two C. Every retained source was opened beyond its abstract; the JSON records the sections examined. No empirical study or POC was run for this dossier.

## Version and date audit

- E01 uses the 2025-07-12 arXiv version, not the earlier announcement date.
- E03's 2026-02-27 journal metadata and full author manuscript were both inspected. The manuscript gives only a month for its own date; no day has been invented. Level A refers to verified journal publication, not a claim that the inaccessible final body was read.
- E04 uses the PDF's 2026-09-06 revision. A revise-and-resubmit statement is not peer-reviewed publication; level B remains appropriate.
- E06 retains [v1, 2026-01-20](https://arxiv.org/html/2601.13597v1) alongside the [final MSR PDF](https://cmustrudel.github.io/papers/msr2026agarwal.pdf): the IDE-first cohort and its complexity estimate changed, as recorded explicitly in RQ3. The final version's conference begins 2026-04-13; its exact publication day could not be verified. These versions are one work, not independent evidence.
- E07 retains preprint level B because a peer-reviewed venue was not verified. An apparent generated HTML affiliation timestamp is not treated as publication metadata.
- E08's date is the documented last update, not a claim that its model coverage is current on access.
- E11 retains [v1, 2026-07-02](https://arxiv.org/html/2607.01904v1) and [v3, 2026-11-10](https://arxiv.org/html/2607.01904v3). Pooled versus decomposed adoption estimates already coexist in v1; the changed revert-outcome wording is preserved in RQ3. The independent audit confirmed the need to distinguish the estimation sample, authored versus merged PRs, and review proxies from actual review hours or quality.
- E11's title and version dates were checked again against its [arXiv record](https://arxiv.org/abs/2607.01904v3) during integration on 2026-11-13; the register uses the record's title, including “2x”. This was a direct retrieval, not an additional search query.
- E12 uses accepted v3, not v2; conference publication is verified separately through PMLR.
- E13's publisher supplies 2026-10-05. “669 developer–repository pairs” is the conservative unit. An unclear observation-window description is not used as a precise duration estimate.

## Evidence handling

E03 is explicitly flagged as vendor-affiliated because Microsoft researchers coauthored the trials. E09 and E10 are vendor-reported audits, with the dated recommendation reversal preserved. E11 is an independent academic analysis of private company data: the firm supplied data but reports no analysis/writing role; this does not remove access and replication limitations. These distinctions are recorded separately from A/B/C evidence levels.

Retained comparisons: E01 versus E02 (earlier slowdown/later uncertain estimates); E01 versus E03 (time versus throughput and different populations); E05 versus E06 (handoff outcomes versus repository quality proxies); E11 versus E13 (company review burden versus controlled comparative review trends); E09 versus E10 (explicit benchmark recommendation reversal). These are not all disagreements about a common causal estimand.

Excluded after inspection: tau-bench (2024) was read, but not retained because E12 supplies newer multidimensional repeated-run evidence within the source budget. The original METR long-task paper was located, but E08 provides the relevant current methodology caveats. General frontier-of-work research was located but not retained for this software-focused core synthesis. “Beyond the hype: Does AI improve developer productivity?” was inaccessible through the attempted publisher path and is not counted as read. Search snippets, press summaries and community comments were not counted as evidence.

The measurement ledger, accounting formulas and owner decision rules in F3.5 are original proposals. Citations explain their motivation; they do not imply the complete framework was tested by any source. Source findings are summarized sparingly to leave room for the parent synthesis without reproducing full source arguments.

## Access routes and limitations

Publisher/NBER access for E04 was unavailable; the author's full PDF was used. E06's DOI endpoint failed, but the final author-hosted PDF states its venue and DOI. E12's final PDF route did not render; the accepted full HTML and proceedings metadata were used. No inaccessible page was counted as substantive reading. Full article access did not require access to private accounts or other machine folders.
