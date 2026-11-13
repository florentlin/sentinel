# Independent RQ1 audit

Date: 2026-11-13. Read-only review of `sota/RQ1.md` and its source ledger, with direct primary-source inspection. No discovery searches; no RQ1 edits.

**Verdict: bounded audit clean, with one recommended scope clarification.** This audit covers M11, M09 and the separation of proposals from reported findings; it is not a full recheck of all twelve sources.

- **M11:** F1.5's figures match Tables 1–2. Its task-horizon limitation matches section 4.1 and Appendix B.2; its token-accounting caveat matches Appendix B.5. It appropriately avoids inferring owner-time savings. Optional precision: name incompletely counted diagnostic calls and state that costs are not compute-matched. [StateHarness, sections 4.1–4.4 and Appendix B.2–B.5](https://arxiv.org/html/2610.17616v1).
- **M09:** The abstract/body scope mismatch is real and the draft appropriately retains it. Clarify the sentence about langmem/cognee by identifying **direct insertion**. Section 4.1 separately reports that indirect ingestion can leave both policies present without a revocation mark; absence of a marked-revoked record is not necessarily successful updating. Suggested addition: “These default-retrieval results concern marked records under direct insertion; indirect ingestion introduces a separate failure to record revocation.” [Revocation study, section 3.3/Table 3 and section 4.1](https://arxiv.org/html/2609.08258v1).
- **Proposal separation:** The opening framing, operating model, scenario, comparison-table extension column and measurement definitions are explicitly labeled as proposals or inferences. I found no proposed metric presented as an observed empirical result.

No other correction is required within this audit's scope. Keep the current caution against universal product conclusions and against equating continuous benchmark chains with interrupted multi-session collaboration.
