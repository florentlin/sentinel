# RQ2 research and reading notes

Access/cutoff: 2026-11-13. Scope: coordination and human control, not a POC. All files and browsing were restricted to the assigned workspace and web.

## Evidence handling decisions

- Keep twelve substantive sources: two level A, nine level B, one level C. Corporate authorship is flagged separately from evidence level. A publicly accessible preprint remains B even when the authors work for a model vendor.
- Source dates identify the exact versions read. C01 uses the 2025-10-26 manuscript version with NeurIPS 2025 peer-review independently verified; the proceedings' exact publication day was not invented. C09's 2019-05-02 publication date is verified by the ACM DOI metadata. All accesses are 2026-11-13.
- Read relevant methods, results and limitations in full-text HTML/PDF rather than counting search abstracts. The JSON read_scope fields record the scope, without claiming every appendix was read.
- C04's longer 2025-12-29 preprint is not silently promoted to level A because a related, shorter and differently authored paper appeared at CHI EA 2026. The publisher endpoint for the latter failed; the preprint is the cited evidence.
- Exclude the Chi longitudinal single-developer paper from the cited corpus: it is highly relevant but the available author record was abstract-only and the publisher returned 403. Do not claim that no such research exists.
- Treat C07's classroom deployment and its TRAIL platform description as the same research program, not independent replications; only the substantive deployment is counted.
- C08 explicitly simulates every collaborator; keep its result separate from real-human field evidence.
- Preserve the apparent disagreement between C10's internal research gains, C02's task-dependent gains/losses and C03's costly software accuracy gains. Compare settings and denominators instead of averaging results or selecting the newest claim.
- Security design guarantees in C06 and implementation outcomes in C12 answer different questions. State threat-model and utility limits instead of interpreting either as a universal security verdict.

## Reading anchors for audit

These are navigation locators into the cited full texts, not additional evidence sources.

| Source | Relevant full-text anchors |
|---|---|
| C01 | Sections 3–4; section 4's verification discussion; NeurIPS proceedings metadata |
| C02 | Sections 3.1, 4.1, 4.2 and 5; canonical architecture and budget definitions |
| C03 | Sections 2.1–2.3, 4.1–4.2 and 6 |
| C04 | Sections 3.1, 3.2.3–3.2.5 and 4.1–4.2 |
| C05 | Sections 2.1, 4.1, 4.7 and 4.8 |
| C06 | Sections 3.1, 4.5, 4.10 and 5 |
| C07 | PDF pages 5–14; Methods configuration-history subsection and Limitations |
| C08 | Sections 4.2–4.4, 5.1–5.5 |
| C09 | PDF guideline table, phase-3 methods and discussion/limitations |
| C10 | Benefits, architecture and production reliability sections |
| C11 | Sections 4.1, 4.2, 5.3 and 5.4 |
| C12 | Sections 11.1–11.5, tables 3–4 |

## Synthesis boundaries

F2.1–F2.7 state bounded findings; F2.8 is explicitly a proposed arrangement and evaluation design. No evidence establishes that this complete arrangement maximizes productivity for one part-time owner. Proposed metrics are operational choices, not measurements already observed in this project.

No quoted passages were copied into the synthesis. Source summaries are deliberately short to leave room for cross-question use without reproducing long portions of any paper. Parent synthesis should cite finding IDs where possible and avoid repeating every result.
