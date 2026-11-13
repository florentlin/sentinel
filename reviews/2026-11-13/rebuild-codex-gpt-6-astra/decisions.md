# Research decisions

All decisions below were made on 2026-11-13 for the brief dated 2026-11-13.

| ID | Date | Choice | Reason and consequence |
| --- | --- | --- | --- |
| D01 | 2026-11-13 | Stop at a critical state-of-the-art review. | The brief defers the POC and paper. Evaluation designs and hypotheses are proposals; no experiments or implementation are implied. |
| D02 | 2026-11-13 | Use three core questions and one secondary question. | State continuity, coordination, and evidence of efficiency are separate necessary problems. A secondary adoption question makes the result useful to one part-time owner without claiming a new body of owner-specific trials. |
| D03 | 2026-11-13 | Treat the project episode, not an isolated chat, as the target unit. | This follows the brief's many-session goal and prevents benchmark task scores from being mistaken for project-level effectiveness. |
| D04 | 2026-11-13 | Use parallel research tracks for RQ1-RQ3, followed by one integration and audit pass. | The brief permits sub-agents. Each track has separate output ownership and source-key prefixes; the owner of the dossier reconciles scope, source registers, and cross-cutting claims. |
| D05 | 2026-11-13 | Read only this workspace and the public web. | This is an explicit constraint in the brief. No private connectors or files elsewhere on the machine are used. |
| D06 | 2026-11-13 | Prefer substantive original text to discovery summaries. | Search snippets identify candidates; they do not establish findings. Inaccessible or abstract-only candidates do not satisfy the ten-read-source rule. |
| D07 | 2026-11-13 | Keep publication level separate from evidence strength and affiliation. | Peer review does not establish field causality; vendor-authored preprints remain flagged even when classified B. Official capability descriptions establish documented behavior, not measured owner-time savings. |
| D08 | 2026-11-13 | Preserve dated contrary findings and version changes. | Different tasks, populations, models, and measures can produce opposing outcomes. Newer evidence is not automatically a correction of older evidence. |
| D09 | 2026-11-13 | Use an explicit cutoff and label undated pages by access date. | This keeps the review reproducible without inventing publication dates or treating dynamic documentation as a fixed paper. |
| D10 | 2026-11-13 | Do not assume a specific weekly availability, technology stack, or cash budget. | None is specified. Adoption gates are conditional; numerical hypothesis thresholds are review choices for later testing, not sourced effect estimates. |
| D11 | 2026-11-13 | Count total owner work and quality before recommending additional automation. | The proposed metric includes setup, review, correction, context recovery, and maintenance; unattended compute and other people's effort remain visible separately. |
| D12 | 2026-11-13 | Include a non-software field experiment without treating it as a long-project trial. | P06 broadens the review beyond coding, but its short product-innovation exercise cannot establish autonomous project management or a part-time owner's net savings. Software remains overrepresented in the retained empirical evidence. |
| D13 | 2026-11-13 | Count alternate versions of a work once, while preserving material differences. | M07, E06 and E11 retain dated earlier versions beside later versions. E11's pooled and decomposed estimates use different specifications; they must not be presented as a numerical reversal between versions. |
| D14 | 2026-11-13 | Separate verified publication status from the accessible text actually read. | E03 has verified journal publication but an accessible author manuscript; E06 has a final conference PDF but no independently verified publication day. The register and reading scopes disclose these boundaries. No exact day is fabricated. |
| D15 | 2026-11-13 | Retain disagreements within sources as well as between sources. | M09's abstract and configuration-specific body do not have identical scope. RQ1 records the discrepancy and distinguishes direct insertion from indirect policy ingestion instead of asserting universal revocation failure. |
| D16 | 2026-11-13 | Qualify claims of controlled multi-agent comparisons. | An independent audit found that C02's reported budget matching is difficult to reconcile with appendix iteration ceilings. RQ2 now states that limitation. C03's worktree gain remains explicitly associated with higher cost. |
| D17 | 2026-11-13 | Name the actual outcome and estimation sample in the enterprise evidence. | The E11 audit led to “authored PRs per developer-month,” 564 developers in the estimation sample within the 802-person panel, and explicit separation of review-volume/comment proxies from measured review hours or quality. |
| D18 | 2026-11-13 | End with eight falsifiable hypotheses and distinguish chosen thresholds from findings. | H1–H8 specify comparisons and outcomes for later work. Their numerical thresholds are provisional review choices, not values validated by the cited literature. A small owner-specific study may remain inconclusive. |
| D19 | 2026-11-13 | Preserve reading ledgers, search dispositions and audit notes alongside the requested files. | These supporting artifacts make source selection and claim corrections inspectable. The two Python scripts assemble registers and check research documents; they are not an agent POC. |
| D20 | 2026-11-13 | Report local validation separately from the brief's unspecified checker. | No external checking script was supplied in the workspace. The local checker verifies document and citation structure; source entailment and transfer limits require manual review. |

## Integration and claim audit

The final corpus contains 43 distinct retained sources: 11 A, 23 B, nine C and no D. All are marked read after substantive original text was inspected. RQ1 cites 12, RQ2 cites 12 and RQ3 cites 13; secondary RQ4 cites ten, including four reused sources. Publication level is not a confidence ranking. The review makes no claim of exhaustive retrieval or independent experimental replication.

The consolidated log records 50 actual search queries and four separately labeled direct-retrieval entries. Opening known source URLs and reading additional ranges are not counted as new searches. Access failures and discovery-only exclusions remain visible in the track notes. The research cutoff is 2026-11-13; the latest retained dated revisions are 2026-11-10. Undated documentation is labeled by access date.

Manual integration checked factual paragraphs and table claims for source citations, separated proposals from reported results, and reviewed vendor labels, denominators and dated tensions. Independent primary-text spot checks are preserved in [the RQ1 audit](research/audit-RQ1.md), [the RQ2 audit](research/audit-RQ2.md), and [the RQ3 audit](research/audit-RQ3.md). Their requested substantive corrections were incorporated in the final syntheses as D15–D17 describe. Audit notes retain the findings as recorded before correction.

Unresolved limits remain explicit: the owner's domain, available hours and budget are unknown; much of the evidence concerns software or bounded benchmarks; some field data are private; documentation can change; and the complete proposed operating pattern has not been evaluated. These constrain adoption claims but do not prevent completion of this state-of-the-art review. No POC, empirical study or paper has been produced.

## Validation result

On 2026-11-13, `python research/build_registers.py` regenerated the 43-source register and 50-query search log from the final reading ledgers. Then `python research/check_deliverables.py` returned **PASS** with exit code 0. The [validation report](research/validation.md) records per-question source counts, source-table integrity, citation resolution, search-log completeness against the track logs, and the eight sequential, cited hypotheses at the end of the synthesis.

The local result does not represent execution of the unspecified external checker mentioned in the brief. Structural checks cannot prove source truth or claim entailment; the manual review and independent spot checks above supply the separate evidence audit.
