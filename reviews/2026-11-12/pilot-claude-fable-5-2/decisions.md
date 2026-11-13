# Decisions

All decisions were taken on 2026-11-12, the day of the run. Each entry gives the choice, then the reason.

## Framing

1. One research question, marked core, split into four facets (continuity, change, people and roles, efficiency). Why: the brief limits the framing to one question; its three difficulties (many sessions, several people and roles, information that changes) plus the word "efficiently" map onto facets, which keeps the synthesis and the hypotheses organised without adding question IDs.
2. The unit of analysis is the project, and coding agents are the main evidence base, with knowledge-work studies added for the people facet. Why: nearly all measured evidence on agents acting over many steps concerns software work; the brief does not restrict the domain, and the team questions are better covered outside software.
3. Excluded: model training, agent and memory security, vendor comparisons, effects on employment and skills. Why: none of them helps one owner decide how to run a project, and security needs its own review.
4. Time window 2024-03-13 to 2026-11-12, weighted toward 2025-01-01 and later. Why: results change with each model generation; older sources were kept only when they define a concept still in use (knowledge conflicts, long-term memory abilities, the human–AI meta-analysis).
5. The measurement section defines both how findings are graded in this state of the art and which measures the later POC will use. Why: the brief asks how answers will be measured, and the hypotheses are only testable if their measures exist before the POC is designed.

## Search and selection

6. 54 web searches, all run by the main agent and all logged in `search-log.md`, plus 8 direct fetches logged separately. Standard mode for known titles, extended mode for open topical queries and for material from 2026. Why: the brief requires every search to be logged, so searching was not delegated; extended mode costs more and was kept for queries where standard results would be thin or outdated.
7. Stop rule: searching stopped when each facet had at least three sources read with at least one of level A or B, and when new queries returned mostly sources already seen. Why: one day, one part-time owner; the aim is a usable state of the art, not an exhaustive one.
8. Primary sources were preferred and second-hand summaries rejected. Three exceptions, each labelled in the text: a press article and the authors' abstract for the Chen and Stratton paper, a co-author's post for the Procter and Gamble field experiment, and two practitioner or community accounts of the OpenAI harness post. Why: in those three cases the primary document could not be read (see entry 14) and the finding mattered for the people and efficiency facets.
9. Sources found but not read are named in `search-log.md` with the reason for rejection. Only one unread source has a row in `sources.md` (the OpenAI post, `read` = no), because two cited accounts describe it. Why: `sources.md` should show what the synthesis rests on; the search log shows what was left out.

## Reading

10. Reading was delegated to fetch sub-agents: 22 runs, each given the URLs and a fixed report template (access status, authors, dates, method, findings as verbatim quotes with their numbers, limitations, relevance to the facets), with the instruction to write "not found" instead of guessing. Why: this session has no direct page-fetch tool; a fixed template keeps reports comparable, and verbatim quotes limit transcription errors.
11. `read` = yes means that the source's own page was fetched on 2026-11-12 and that its body was read, not only its abstract. "partial" in `sources.md` marks sources for which the fetch tool returned the first part verbatim (about 39,000 to 79,000 characters) and the later sections or appendices only as an extraction. Why: the brief ties `read` to the source itself; the partial mark keeps the limit visible. One row (`chen2026abstract`) is an author page on which only the abstract of a paper could be read, and its title cell says so.
12. Figures in `sota/` come from verbatim quotes in the reading reports. Two statements that rest on the fetch tool's extraction are marked as such in the text (the restart advice of the multi-turn study, the comparison of fixed rules in the irreducible-conflict benchmark), and the three category totals of the multi-agent failure taxonomy are marked as sums of published per-mode percentages. Other extraction-only figures were left out. Why: an extraction is the tool's summary, not the source's wording.
13. A second reading pass re-checked the central figures of six papers (multi-user agents, context files, evolving requirements, multi-agent failures, agents versus human workers, multi-platform memory) with verbatim quotes. Why: these carry the main claims of the synthesis and the first pass had read their results sections only through the extraction.
14. Sources that could not be read, and what replaced them: the OpenAI harness post (HTTP 403; the fetch tool does not allow web.archive.org) replaced by two second-hand accounts; the Procter and Gamble working paper (PDF not parseable, journal page HTTP 403) replaced by a co-author's post; the Chen and Stratton paper (PDF not parseable; this environment has no PDF renderer) replaced by the authors' abstract and a press article; the journal page of the human–AI meta-analysis (login redirect, CAPTCHA on the mirror) replaced by its arXiv version 2; the full 2025 DORA report (PDF above the 10 MB fetch limit) replaced by two official blog posts. Why: the `read` column has to stay true.
15. `sota/` paraphrases its sources and quotes only short phrases. Why: the synthesis has to be readable by itself, and long quotations add nothing to a dated, cited claim.

## Classification

16. Level A only when the page read states acceptance at a peer-reviewed venue or gives a journal reference. Workshop papers are level B. arXiv papers with no stated acceptance are level B even when a search snippet named a venue (the multi-agent failure taxonomy, the memory-agent benchmark, the multi-turn study, the knowledge-conflict survey). Why: the level has to rest on what was read, and a conservative level cannot overstate the evidence.
17. Documents written by an organisation about its own product, model or internal use are level C, including when they are posted on arXiv (Zep, Caura.ai, the Microsoft rollout study) or report research (Chroma, DORA, Anthropic usage data). Benchmarks written by companies that evaluate third-party systems (Patronus AI, Scale AI) are level B, with the affiliation named in the text. Why: the brief asks to flag vendor claims; what matters is the conflict of interest, not the publication channel.
18. Every line in `sota/` that cites a level C source contains the words "vendor claim". Why: a uniform flag is easy to read and easy to check.
19. METR is level B, including its assessment of Anthropic. Why: it is an independent research organisation; the assessment itself states that the assessed company redacted most of the evidence, and the synthesis repeats that caveat.
20. The four level D sources are used only where nothing better could be read, and the text says what they are (press report, co-author's account, community account, practitioner article). Why: they add information but little evidential weight.

## Dates and citations

21. The `date` column holds the first publication date; the version read is given in the title cell. Undated web pages carry the retrieval date and say so. arXiv dates are those shown on the abstract page, including two cases where the identifier suggests a later month (2604.08567 dated 2026-03-19, 2608.12355 dated 2026-07-04). Why: the brief asks for absolute dates, and a date not printed on the source should not be invented.
22. In `sota/` every date is written YYYY-MM-DD, versions are dated, venues are named without their year, and relative expressions of time are avoided. Why: brief rule; the findings age fast, so each one needs its date.
23. Citation keys use lowercase letters and digits only: first author or organisation, year, short tag. Why: unambiguous and easy to match against `sources.md`.
24. In `sota/` every line that is not a heading carries at least one citation to a source read, and square brackets are used for citations only (intervals are written "CI a to b"). Why: this makes the rule "every factual claim cites a read source" checkable line by line.

## Synthesis

25. `sota/RQ1.md` is organised by facet, then lists contradictions with both versions and their dates, then gaps. `sota/README.md` holds what cuts across the facets, the practices ranked by strength of evidence, the reading for one part-time owner, and the hypotheses. Why: the brief asks for one synthesis per question and one cross-cutting synthesis; with a single question, the cross-cutting part is the place for ranking and implications.
26. Confidence labels (high, medium, low) follow the rule stated in `framing.md`. Why: one stated rule, applied the same way everywhere.
27. Contradictions are kept even when the sources measure different things, with a note on what differs. Internal inconsistencies noticed inside three sources are listed too. Why: brief rule; the owner should see where the literature does not agree before designing the POC.
28. The 14 hypotheses are written so that one part-time owner can test them in a POC: each names a comparison and a measure from `framing.md`. Their thresholds (for example 5 points, 10 sessions) are proposals to revise when the POC is designed. Why: the brief asks for testable hypotheses; a threshold makes a hypothesis falsifiable.
29. Disclosure: this review was produced by an AI model made by Anthropic. Seven sources are Anthropic documents, one independent assessment concerns Anthropic, and the leaderboard figure cited for whole-project work concerns a model of the same family as the one that wrote this review. They are handled like every other source of their level (level C sources are flagged as vendor claims), the leaderboard figure is given without comment on the model, and no finding rests on Anthropic sources alone. Why: the owner should be able to judge a possible bias.

## Not done

30. No POC, no paper, no interviews, no reading in languages other than English. Why: outside this run, as the brief states.
31. Not read although relevant, for lack of time or access, and worth reading before the POC: the full Chen and Stratton paper, the Procter and Gamble paper, the full 2025 DORA report and the OpenAI harness post (all four need a manual download), and the benchmarks and surveys rejected as overlapping in `search-log.md` (SWE-EVO, CompactionBench, MACBench, MemOps, the survey of always-on agents, GateMem, LatticeMind). Why: they could change details of facets A to C, in particular on compaction and on shared memory.
