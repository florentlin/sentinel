# A2 — Evolving context

> **RQ2** — How to turn a stream of heterogeneous, sometimes contradictory information into reliable, dated, traceable knowledge?
>
> Reviewed: 2026-10-02 · Notes: [a2a — context and memory](notes/2026-09-23/a2a-context-memory.md), [a2b — contradictions and sources](notes/2026-09-23/a2b-source-contradictions.md), [verification of 2026-09-24](notes/2026-09-24/check-a2-evolving-context.md), [contextual retrieval, 2026-10-02](notes/2026-10-02/contextual-retrieval.md), [benchmarks, 2026-10-02](notes/2026-10-02/benchmarks-and-skill-reuse.md)

## Findings

### Context degrades, even at 1M tokens

1. **Degradation with length is robust.** Even when the information is perfectly retrieved, almost all tested models lose accuracy: 13.9 to 85 points up to 30K tokens, especially small open models. The loss is worse on coherent text and close distractors, such as code or documentation. In 2026, after 800K tokens, three frontier models miss 2 to 30 times more dangerous agent actions. [liu-2024-lost, hsieh-2024-ruler, modarressi-2025-nolima, chroma-2025-contextrot, du-2025-length, martin-2026-classifierrot — A/B]
2. **2026 progress is real but not monotonic.** On MRCR v2 at 1M tokens, the best published score goes from 78% (Opus 4.6, 2026-02) to 96% (GPT-6 Astra, 2026-09-03), but Opus 4.7 falls back to 32%. Anthropic has not published this test since 2026-05. Its marketing blog (2026-03-13) contradicts its documentation on compaction. [anthropic-2026-1m, anthropic-2026-opus47-card, openai-2026-gpt55, openai-2026-astra, anthropic-2026-opus48-card, anthropic-2026-opus55-card, anthropic-compaction-doc — C, vendor figures]
3. **In long sessions, instruction adherence declines.** Each generated function reduces the odds of compliance by about 5.6%, a non-linear effect, spotted post hoc. Between 25 and 500 lines, instruction file size has no detectable effect. The Claude Code docs claim the opposite, without measurement. [mcmillan-2026-adherence — B, single author; claudecode-memory — C]

### Context engineering: convergence of practices, thin evidence

4. **The players converge**: files as external memory, on-demand loading (context, tools, skills), compaction, subagents, stable prefix for the cache. Announced gains come mostly from Anthropic's internal evaluations (+39%, −84% tokens). [anthropic-2025-context, anthropic-2025-contextmgmt, manus-2025-context, langchain-2025-context — C]
5. **Independent measurements favor simplicity.** Masking old tool outputs works as well as an LLM summary, at slightly lower cost. Both more than halve the cost of a context left to grow. Rewriting the whole context at every step ends up collapsing it. Incremental updates do better: +8.6 to +10.6%. [lindenbauer-2025-complexity, zhang-2026-ace — A]
6. **By default, instruction files do not help; how they are produced decides.** No significant effect on success: LLM-generated, −0.5 to −2 points for +20 to +23% cost; written by developers, +2.4 points (+7 versus the generated ones) for up to +19%. General repo descriptions do not help. A guide refined with synthetic probes raises resolution from 25.5 to 33% (a single open model). [gloaguen-2026-agentsmd, shepard-2026-probe — B]

### Memory: benchmark saturation, weakness on updates

7. **Memory system scores are no longer comparable.** On LoCoMo and LongMemEval, mem0 reports over 90% (2026-04), with divergent, publicly contested protocols. Plain files reach 74% on LoCoMo. [letta-2025-filesystem, zep-2025-mem0, mem0-2026-algo — C]
8. **The common weak point is updating facts.** Depending on the system, 5 to 62% of expected updates are done correctly. The dominant failure is omission. Figures from the top-ranked vendor (MemOS). [chen-2025-halumem — B]
9. **2026 trend in coding agents: explicit, inspectable memory, loaded on demand.** Forms vary: local unversioned Markdown (Claude Code's auto memory), git-versioned files (Letta), linked Markdown notes (Basic Memory), versioned Dolt database (Beads). [claudecode-memory, letta-2026-contextrepos, basic-memory, beads — C/D]

### Contradictions: context wins, so filtering must come first

10. **Models follow the context.** Faced with erroneous content, they abandon correct knowledge more than 60% of the time. Having the model justify or repeat the context increases this dependence. The main risk is therefore what is injected: a stale or low-authority fact will be picked up. [wu-2024-clasheval, sun-2026-taskmatters — A]
11. **Models handle conflicts between documents poorly**, especially implicit ones: no tested model reaches 50% on them. Several dated versions of the same fact also mislead them. Measured levers: identifying the conflict type (+5.5 to +9 points), extracting dated facts (81–83% versus 72–78% with RAG, on questions missed without context), having agents debate (+11 to +19 points). [hou-2024-wikicontradict, contextconflict-2026, cattan-2025-conflicts, temporal-qa-2025, wang-2025-madam — A/B]
12. **A cheap detector first.** Lightweight checkers of a claim against a document match GPT-4 at 400 times lower cost (2024). An LLM judge remains inconsistent: step-by-step reasoning helps some models and degrades others. [tang-2024-minicheck, gokul-2025-validators — A/B]
13. **Time and authority are two distinct axes.** Bi-temporality (validity date / recording date), mature in databases, is transposed to agent memory by Graphiti, which invalidates facts without deleting them. The "most recent wins" rule holds only at equal authority: a recent message does not invalidate a contract. Models rank sources, but repeating a low-credibility source reverses this order: authority must be applied outside the model. [fowler-2021-bitemporal, graphiti, cattan-2025-conflicts, schuster-2026-whosefacts — B/C/D]
14. **No benchmark of contradictions on evolving project documents exists**, in French or otherwise (searches of 2026-09-24 and 2026-10-02). The closest one generates synthetic legal documents. [hou-2024-wikicontradict, cattan-2025-conflicts, contextconflict-2026, temporal-qa-2025, mantravadi-2025-legalwiz — A/B] Pieces exist separately, none combining authority, validity dates and late imports: work timelines with conflicting information (Slack, Linear, Git; 47 cases, vendor); requirements that change round after round, where stale superseded behavior causes 28.6% of the failures of mid-range models; the same final specification reached through different revision histories (35 of 100 blocks solved from the direct specification fail on an equivalent history); a policy document that outranks the user; source preferences that repetition of a less credible source reverses. [deshpande-2025-memtrack, shen-2026-evocodebench, wu-2026-specpath, barres-2025-tau2bench, schuster-2026-whosefacts — B]

### Heterogeneous sources and meetings

15. **OCR is no longer the bottleneck on clean PDFs.** Small specialized models lead OmniDocBench (2026-09). The hard points are elsewhere: keeping anchors through to the extracted fact, reading Office formats, emails and spreadsheets. Claude rejects .docx and .xlsx as a document block. [omnidocbench-2026, claude-pdf-doc, docling — B/C]
16. **The meeting → transcription → summary chain accumulates errors.** Whisper invented entire sentences in about 1% of transcriptions (2023). Summaries misattribute remarks and present them as facts. [koenecke-2024-whisper, kirstein-2025-meeting, dialsummer-2026 — A/B]
17. **Meeting notes can now be queried by agents** via MCP (Granola, Notion), which can bypass any validation. [granola-mcp, notion-meeting-notes, notion-mcp-tools — C]

### Retrieval

18. **Better retrieval does not settle contradictions.** Prepending a short context written by a model to each chunk, before embedding and BM25 indexing ("contextual retrieval"), cuts top-20 retrieval failures by 49%, and by 67% with a reranker (codebases, fiction, papers). The study measures retrieval, not answers; its authors advise putting a base under 200,000 tokens entirely in the prompt, with caching. Finding the passage leaves open which of two passages is valid (finding 10). [anthropic-2024-contextual-retrieval, anthropic-cookbook-contextual — C, vendor figures]

## Approaches

| Need | Approach | Support |
|---|---|---|
| Keep the context small | On-demand loading, masking of old outputs, exploration subagents | [lindenbauer-2025-complexity, anthropic-2025-context] |
| Project memory | Versioned files (git), incremental updates, capped index | [zhang-2026-ace, letta-2026-contextrepos, claudecode-memory] |
| Facts that change | Bi-temporal assertion; invalidation without deletion | [graphiti, fowler-2021-bitemporal] |
| Conflicts | Typology + policy per type; light detector → LLM judge → human arbitration | [cattan-2025-conflicts, tang-2024-minicheck] |
| Arbitration | Dated decision that can be superseded (ADR), most authoritative source on the point settled | [nygard-2011-adr] |
| Dependencies | Cascading invalidation of whatever depends on a superseded fact (truth maintenance) | [doyle-1979-tms]; no tool observed does it |
| Provenance | Trace from the source to the requirement (pre-RS traceability); passage-level citations | [gotel-1994-traceability, claude-citations-doc] |
| Retrieval | Agentic search for code; hybrid RAG for docs; graph for multi-hop reasoning, temporal graph for dated facts | [li-2024-selfroute, xiang-2026-graphragbench, graphiti] |

## Tensions

- **Agentic search versus semantic index.** For code, Anthropic prefers agentic search (grep), with no published data (2026-02). Cursor adds semantic search to it: +12.5% correct answers on its internal benchmark. The effect on retained code appears only on large repos. Both are vendors. [cherny-2026-agentic-search, cursor-2025-semsearch — C/D]
- **Compact or start fresh.** For tasks spanning several context windows, Anthropic suggests, in some cases, starting fresh and re-reading the state from files. OpenAI trained its models to compact (2025-11), then added persistent notes with GPT-6 Astra, because each compaction loses details (2026-09-03, experimental). [anthropic-prompting-doc, openai-2025-codexmax, openai-2026-astra — C]
- **Graph or files.** Temporal graphs handle dated facts better; files are readable, versioned and portable. No controlled comparison exists on project memory.

## For the POC

- **Unit of knowledge: the assertion.** Statement, source and anchor, author or speaker, authority, validity date, status (proposed, validated, contested, superseded). Git provides the recording date for free.
- **Source hierarchy declared per project**, never hardcoded: each client validates in its own way.
- **Register of open questions** fed by conflict detection; human arbitration → decision (ADR).
- **Meetings**: time-stamped transcript kept; decisions stored as attributed, low-authority claims until confirmed.
- **Retrieval:** contextual retrieval over the raw documents is an extra E2 condition (B2). For a base under 200,000 tokens, the full prompt (B1) is the vendor's own advice.
- **Possible contribution to the paper:** a test set of contradictions on project documents, with ground truth. The POC's reference scenario can be its first version.
- **Open questions:** which date to keep for a fact (send date, document date, cited date)? Is a single assertion type enough, or should facts, requirements and decisions be distinguished? What arbitration load is acceptable for the team?
