# Decisions

Date: 2026-11-13. Each entry gives the choice, then the reason.

## Framing

- D1. Six research questions, four core and two secondary. Reason: three core questions mirror the three properties of a project in the brief (many sessions, changing and contradictory information, several people and roles) and the fourth fixes what "efficiently" means. The two secondary questions (limits of unattended work, evaluation) serve the POC. A part-time owner cannot carry more than four questions at ten or more read sources each.
- D2. Software work is the main evidence base, with knowledge work where studies exist. Reason: nearly all measured data on agents is there. This is a limit of the result, repeated under "Known weaknesses".
- D3. Time window 2023-01-01 to 2026-11-13. Reason: tool-using agents built on large language models start in that period; older work was not needed once the measurement frameworks could not be fetched.
- D4. Status scale for answers (supported, contested, weak, open) defined in `framing.md`. Reason: it separates what two independent A or B sources agree on from what only vendors say.

## Searching

- D5. All 90 searches were run by the main agent and logged one per line in `search-log.md`. Reason: an exact log; sub-agents were used for reading only.
- D6. The deeper search mode was used for topics dated 2026 and for niche topics, the standard mode otherwise. Reason: cost.
- D7. Stopping rule: stop searching for a question when a batch of searches returns mostly sources already seen. Reason: budget of one part-time owner.
- D8. The search tool returned its summaries in French. They were used only to choose what to read, never as evidence. Reason: a summary is not the source.
- D9. Sources found but not selected are named in the search log with the reason. `sources.md` lists only sources whose own page was fetched. Reason: every row of `sources.md` then has metadata taken from the source itself.

## Reading

- D10. Reading was delegated to fetch sub-agents with one fixed template: fetch status, exact title, authors, date, venue as stated on the page, design and sample, findings with verbatim quotes, limits stated by the authors, notes on versions and conflicts. Reason: the main agent has no page-fetch tool; quotes make each claim checkable.
- D11. `read` = `yes` means that the page of the source itself was fetched in this run and its body extracted. For long papers the fetch tool quotes about the first 39,000 characters and returns an automatic extraction of the rest. Reason: this is what "read the source itself" could mean with the tools available; it is stated here so nobody assumes more.
- D12. Abstract-only and landing-page-only fetches are `read` = `no` and are never cited in `sota/`. Reason: an abstract is not the source; strict reading of the brief.
- D13. Figures that come from the automatically extracted part of a paper carry a † in `sota/`. Reason: they are less certain than quoted text and must be re-checked first.
- D14. No file outside this folder was read or written. The fetch tool stores downloaded PDFs outside this folder; they were not opened. Reason: the brief forbids reading other folders. Consequence: sources available only as PDF stayed unread.
- D15. For arXiv papers the version online on 2026-11-13 was read; `sources.md` says which one when it is not version 1. Reason: several papers changed their numbers between versions.
- D15a. Venues of 15 papers were checked on proceedings or conference pages in a separate fetch pass. Reason: level A must rest on a page, not on memory; two papers turned out to be workshop papers (cemri2025mast, gloaguen2026agentsmd) and stayed at level B, and one venue page could not be fetched.
- D15b. A verification pass fetched the verbatim abstracts of 12 arXiv papers dated 2025 and 2026 and compared them with the extracts. Three findings were corrected (F1.13, F1.17, F3.3), one quote was replaced by the abstract's wording (F3.4) and one explanation by the authors was added (F2.15). Reason: abstract pages are short enough to be returned whole, so they give an independent check on the sub-agents' extracts.

## Grading

- D16. Level A is given only when a peer-reviewed venue is named on a page fetched in this run (arXiv comments field, proceedings page, journal page). Workshop papers and unverified venues stay at B. Reason: no level from memory.
- D17. A preprint written by a vendor to evaluate its own product is level C, not B. Reason: the level should reflect independence. Posts by an independent research organisation (METR) are level B. Practitioner blogs and press are level D.
- D18. Every line in `sota/` that cites a level C source contains the words "vendor claim". Papers at level A or B whose authors work for the vendor of the model or product evaluated are marked "vendor-affiliated authors" in `sources.md` and at first use. Reason: the brief asks to flag vendor claims; a fixed wording can be checked.
- D19. Dates are the first public version (arXiv version 1, or the date printed on the page). The one undated page (product documentation) carries its access date, 2026-11-13. Two pages that print only a month carry day 01, and the type column says so; both are `read` = `no`. Month names are avoided everywhere; study periods are given by year or half-year. Reason: the brief asks for absolute dates in one format.

## Writing

- D20. Each synthesis has the same parts: status, short answer, findings (F identifiers), contradictions (C identifiers), gaps. Reason: hypotheses can then cite findings.
- D21. Contradictions keep both versions with their dates and name the differences in design. No winner is declared. Reason: the brief; most contradictions come from different tasks, agents or dates.
- D22. Keys use lowercase letters and digits only: first author and year where the author was confirmed on the page, topic and year otherwise. Reason: stable, easy to match.
- D23. Fifteen hypotheses, one line each, each naming an intervention, a comparison, a metric and a direction. Bracketed citations in hypotheses use level A and B sources only; findings that are vendor claims are referenced by identifier and marked. Reason: hypotheses should not rest on vendor claims alone.
- D24. Thresholds inside hypotheses are set by this run from the nearest measured value and are not findings: 30 percentage points in H5 (the source measured a move from 4.2% to 91.4%), 40% recall and 90% precision in H6 (the source found about half of the stale statements with at least 93% of findings correct), 15 percentage points in H15 (the source reports 61.2% for single trials and under 25% for all of 8 trials).
- D25. Suggested first batch for one part-time owner: H1, H4, H5, H8, H11, H15. Reason: each needs one person, one agent and seeded test material. H14 needs at least two people; H9 and H10 need several agents.

## Sources selected but not usable (reading backlog)

These could not be read in full. Nothing below is used as evidence in `sota/`. What their abstracts say is given so the owner can decide what to obtain first.

- cui2025fieldexp (priority 1, for the efficiency question): abstract only. The abstract reports 26.08% more completed tasks (standard error 10.3%) across 4,867 developers in three field experiments with a code-completion assistant, and larger gains for less experienced developers. Journal and SSRN pages returned HTTP 403; the draft is a PDF.
- hill2026specs (priority 1, for the control question): abstract only. The abstract reports that specification artefacts in 88,052 pull requests of 119 repositories did not reduce defects, and that no repository in the sample committed the output of spec-driven tools. It is the only quantitative test of spec-driven claims found; the full text is a PDF.
- dellacqua2025cybernetic (priority 2): abstract only. Replaced in `sota/` by the post of a co-author, mollick2025cybernetic (level D), which gives the effect sizes.
- gartner2024contradiction (priority 3, for the contradiction question): abstract only. The abstract reports 99% accuracy and 60% recall for a method combining formal logic and a language model on the requirements of one vehicle project.
- dora2026roi: landing page without findings. Replaced by a press account (infoq2026doraroi) and a post by the same programme (dora2026tensions).
- Never fetched, therefore absent from `sources.md`: "Navigating the Jagged Technological Frontier" (every copy returned HTTP 403 or was a PDF); "The SPACE of Developer Productivity" in ACM Queue (HTTP 403); the OpenAI post on harness engineering (HTTP 403); the journal article by Gärtner and Göhlich in Automated Software Engineering (login redirect); AGM-Bench (workshop poster page with an abstract and no date; the paper host blocked automated access).

## Known weaknesses

- Counts: 89 sources listed, 84 read (23 at level A, 33 at B, 24 at C, 4 at D).
- Extraction through sub-agents can misquote. Any figure reused in the paper should be re-checked against the source, starting with the † figures.
- The evidence leans on software engineering and on sources in English.
- Many sources dated 2026 are preprints; several fixes for the contradiction question rest on one preprint each.
- Sources about the same product generation disagree less than sources a year apart; results from 2025 tools may not hold for 2026 tools.
- Vendor posts carry most of the practical guidance. They are flagged, kept apart from the "supported" status, and turned into hypotheses instead of recommendations.
