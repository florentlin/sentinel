# External benchmarks, skill reuse and scenario representativeness (2026-10-02)

Research note, 2026-10-02. Raw material for the POC owner's questions on overfitting and representativeness; not a synthesis.

**Method.** All sources were read on 2026-10-02 in primary form: arXiv abstract pages (plus full-text HTML when a figure is quoted), OpenReview API records for venues, Hugging Face API, dataset cards and datasets-server, and anonymous shallow clones (commit date given). openai.com returned HTTP 403: OpenAI blog posts were **not** read, and no reader service was used; the OpenAI CDN annotation file and `evals.openai.com` were reachable. GitHub issue and PR pages were not opened. "Our computation" means a figure I derived from a primary data file.

**Summary**

- No public benchmark reproduces E2: heterogeneous project documents, an authority hierarchy, validity dates, a late import of an old message and an injection. Closest pieces: MEMTRACK (Slack, Linear and Git timelines with conflicts), EvoCode-Bench and SpecPath (superseded requirements), τ-bench (policy outranks user), and authority probes (Whose Facts Win, AuthorityBench, ManyIH-Bench).
- No benchmark found separates event date from import date (searches of 2026-10-02). E12 is original to our scenario.
- For a graded-difficulty ablation, Terminal-Bench 2.0 and SWE-bench Verified are cheap, public and run in Harbor with Claude Code, Codex and OpenCode. The easy tiers are near ceiling, though, and no study stratifies harness ablations by *task* difficulty, only by *model* capability.
- Third-party skills: the average gain is small and heterogeneous; one-shot self-generated skills hurt; 13 to 37 % of marketplace skills are flagged, depending on the study.
- Representativeness can be argued with the methods benchmark builders use: construct definition, taxonomy mapping, practitioner rating, blind re-solve, trivial-agent controls and held-out scenarios. Protocol in §D.

---

## A. Benchmarks on evolving, updated or contradictory information

### A1. Memory and knowledge-conflict benchmarks (mostly QA)

| Benchmark (key) | What is tested | Size | Format | Authority / validity dates | License | Claude Code, Codex, OpenCode | E2 fit |
|---|---|---|---|---|---|---|---|
| MemoryAgentBench, FactConsolidation ([arXiv 2507.05257](https://arxiv.org/abs/2507.05257) v4 2026-06-28; ICLR 2026 per OpenReview; [HF](https://huggingface.co/datasets/ai-hyz/MemoryAgentBench)) | 4 memory competencies; "Conflict Resolution" (README) is renamed "Selective Forgetting" in v4. FactConsolidation uses MQuAKE counterfactual edit pairs, the new fact placed after the old one, in single-hop (SH) and multi-hop (MH) variants | 146 contexts on HF; Conflict_Resolution = 8 contexts (6K to 262K tokens) × 100 questions = 800 (our count of the parquet file) | QA after chunked injection of numbered fact lists | Order only: "newer facts have larger serial numbers"; no authority, no dates | Code MIT; HF card MIT; the paper says data CC BY 4.0 (inconsistent) | Own Python harness (long-context, RAG, mem0, Letta, Cognee); no CLI adapter | Low to medium: a cheap probe of "latest wins", including multi-hop propagation |
| LongMemEval ([arXiv 2410.10813](https://arxiv.org/abs/2410.10813), ICLR 2025; [repo](https://github.com/xiaowu0162/LongMemEval)) | 5 abilities, including knowledge updates and temporal reasoning | 500 questions: 78 knowledge-update, 133 temporal, 30 abstention (our count); `_S` ≈ 115k tokens | QA over timestamped chat sessions | Session and question dates; no authority | MIT | Python QA harness only | Low (personal chat) |
| LongMemEval-V2 ([arXiv 2605.12493](https://arxiv.org/abs/2605.12493), 2026-05-12) | Memory of web-agent experience: dynamic state tracking, "premise awareness" | 451 questions; up to 500 trajectories and 115M tokens | QA over agent trajectories | Trajectory order; no authority | Apache-2.0 | Ships a Codex CLI (v0.117.0) memory baseline | Low to medium |
| LoCoMo ([ACL 2024](https://aclanthology.org/2024.acl-long.747/); [repo](https://github.com/snap-research/locomo), last commit 2024-08-12) | Very long conversations: QA, event summaries | 10 conversations, 1,986 QA in 5 categories, including temporal and adversarial (our count) | QA | Session dates; no authority | CC BY-NC 4.0 | Harbor adapter: 10 tasks, the agent reads `/app/conversation.md` and writes `answers.json` | Low; saturated (see A2 in the registry) |
| BEAM ([ICLR 2026](https://iclr.cc/virtual/2026/poster/10006595); [repo](https://github.com/mohammadtavakoli78/BEAM)) | 10 abilities, including **Contradiction Resolution** and **Knowledge Update** | 100 conversations, 2,000 validated questions, 128K to 10M tokens | QA graded by an LLM judge | No authority; date modelling not checked | Code MIT, data CC BY-SA 4.0 | Python only | Low to medium |
| MemoryArena ([arXiv 2602.16313](https://arxiv.org/abs/2602.16313), ICML 2026) | Memory across interdependent agentic sessions | not checked | Agentic | No conflicts | not checked | not checked | Low. Useful finding: agents "with near-saturated performance on existing long-context memory benchmarks like LoCoMo perform poorly in our agentic setting" |
| MEMTRACK ([arXiv 2510.01353](https://arxiv.org/abs/2510.01353), SEA workshop @ NeurIPS 2025; **vendor**: Patronus AI) | Enterprise timelines across Slack, Linear and Git, with "noisy, conflicting, cross-referring information" | 47 datapoints; "the best performing GPT-5 model only achieves a 60% Correctness score" | Agentic environment plus questions | Event timestamps; no source-authority modelling found in the paper | None stated; data on a Google Drive link (not downloaded) | Own environment | **Closest in content**, impractical (size, licence) |
| ConflictBank ([arXiv 2408.12076](https://arxiv.org/abs/2408.12076); [NeurIPS 2024 poster](https://neurips.cc/virtual/2024/poster/97447)) | Misinformation, temporal and semantic conflicts | 7,453,853 claim-evidence pairs, 553,117 QA | QA | Temporal claims carry start and end timestamps; evidence styled as Wikipedia, book or news (style, not rank) | CC BY-SA 4.0 (README; no licence on the HF cards) | — | Low; detector calibration |
| WikiContradict (`hou-2024-wikicontradict`) | Real contradictions inside Wikipedia | 253 instances | RAG QA | Explicitly equal authority: passages "originate from the same source and have equal trustworthiness" | MIT (HF card) | — | Low to medium (implicit conflicts) |
| ClashEval (`wu-2024-clasheval`) | Model prior vs perturbed context | > 1,200 questions, 6 domains | QA | None | **No licence file** in the repo | — | Low |
| CONFLICTS (`cattan-2025-conflicts`), ContextConflict (`contextconflict-2026`) | Conflict taxonomies, with an expected behaviour per type | ContextConflict: 5,781 samples, 6 types including temporal | QA and summarization | ContextConflict reports "a consistent model bias towards earlier evidence" | — | — | Taxonomy source for C1–C7 (§D) |
| HoH ([ACL 2025](https://aclanthology.org/2025.acl-long.301/)) | Outdated information alongside current information in RAG | not checked | QA | Fact evolution via token-level diffs | not checked | — | Low to medium |
| evolveQA ([arXiv 2510.19172](https://arxiv.org/abs/2510.19172), 2025-10-22) | Evolving facts from AWS updates, Azure changes, WHO reports | not checked; "performance drops of up to 31%" | QA | Time-stamped corpora | not checked | — | Low to medium |
| ConfRAG ([ACL 2026](https://aclanthology.org/2026.acl-long.11/)) | Contradictory web references | 1,814 questions, 9.58 paragraphs on average, 57.2 % with explicit contradictions | QA | Not modelled (per the abstract) | not checked | — | Low |

### A2. Agentic and coding benchmarks with changing or underspecified requirements

| Benchmark (key) | What is tested | Size | Format | Authority / dates | License | Claude Code, Codex, OpenCode | E2 fit |
|---|---|---|---|---|---|---|---|
| **EvoCode-Bench** ([arXiv 2605.24110](https://arxiv.org/abs/2605.24110), 2026-05-22; [repo](https://github.com/UniPat-AI/EvoCodeBench)) | Keeping a codebase working "as requirements change"; each round is annotated `extension`, `correction` or `conflict` | 26 tasks, 227 rounds (5 to 15 per task) | Agentic, persistent workspace, cumulative tests | Supersession by later rounds from the same user; no authority | Data CC-BY-NC-4.0 (HF), code MIT | Harbor multi-step; the README gives a `claude-code` example; results use `terminus-2` | **High for the "stale superseded behavior" failure label** (28.6 % of mid-tier failures in the v1 paper analysis, which predates the withdrawal). The authors withdrew all numbers dated before 2026-06-20 after finding that agents could read the verifier; v2 table of 2026-06-25: Opus 4.8 59.1, GPT-5.5 29.5 |
| **SpecPath** ([arXiv 2608.09799](https://arxiv.org/abs/2608.09799), 2026-08-10) | "Active-contract resolution": the same final contract reached by different revision paths (duplicate, split, override, cancellation) | 5 tasks from real PRs; 14 configurations (7 models × mini-swe-agent or OpenHands) | Agentic, paired executable outcomes | Supersession and retraction; no authority | Artifact link **not found** in the paper | Not tested with vendor CLIs | **High as a method**: "35 of 100 complete blocks that succeed on the direct specification fail on at least one equivalent history" |
| SWE-Interact ([arXiv 2606.30573](https://arxiv.org/abs/2606.30573), 2026-06-29; **vendor**: Scale AI; [repo](https://github.com/scaleapi/SWE-Interact)) | A simulated user "progressively reveals requirements… revisions, and new constraints" | 75 tasks | Agentic, Harbor plus an MCP `ask_user` tool | Evolving requirements; no authority | Apache-2.0 | **Run configs ship** for Claude Code, Codex, OpenCode and Kimi CLI; the simulated user is GPT-5.5 | Medium: "roughly 50% of single-turn baseline tasks but only 25% of the corresponding SWE-Interact tasks" |
| Ambig-SWE ([arXiv 2502.13069](https://arxiv.org/abs/2502.13069), ICLR 2026) | Detecting underspecification and asking questions; SWE-bench Verified issues summarized | 500 issues × 3 settings (Full, Hidden, Interaction) | Agentic (OpenHands), GPT-4o as user proxy | None | MIT (fork of OpenHands) | No | Low to medium: interaction yields improvements "up to 74% over the non-interactive settings" |
| HumanEvalComm ([arXiv 2406.00215](https://arxiv.org/abs/2406.00215), TOSEM 2025) | Asking clarifying questions when a description is ambiguous, **inconsistent** or incomplete | 762 modified descriptions (164 per single issue type, plus combinations) | Code generation | None | not checked | No | Low |
| MemoryCode ([arXiv 2502.13791](https://arxiv.org/abs/2502.13791), ACL 2025) | Coding instructions spread over sessions, mixed with irrelevant content | not checked | Multi-session code | Instruction updates | not checked | No | Low to medium |
| SlopCodeBench ([arXiv 2603.24755](https://arxiv.org/abs/2603.24755)), SWE-EVO ([arXiv 2512.18470](https://arxiv.org/abs/2512.18470)) | Iterative extension and code quality; evolution from release notes | 36 problems / 196 checkpoints; 48 tasks | Agentic | None | not checked | not checked | Low (no conflicts) |
| SWE-bench Pro, ablation ([arXiv 2509.16941](https://arxiv.org/abs/2509.16941) HTML, Table 3) | Effect of requirements written by humans | Public set | Agentic | — | — | — | Evidence that specification matters: GPT-5 (high) 25.9 % with "Problem Statement, Requirements, Interface" vs 8.40 % with the problem statement only; Opus 4.1 22.7 % vs 8.20 % (cap of 50 turns and $2) |
| τ-bench family ([τ](https://arxiv.org/abs/2406.12045) 2024-06-17; [τ²](https://arxiv.org/abs/2506.07982) 2025-06-09; [τ-Knowledge](https://arxiv.org/abs/2603.04370) 2026-03-04; [repo, τ³ v1.0.1](https://github.com/sierra-research/tau2-bench), commit 2026-09-28) | A policy document outranks user requests (airline `policy.md`: "You should deny user requests that are against this policy."); simulated user; pass^k | Base split: airline 50, retail 114, telecom 114, banking_knowledge 97 with about 700 documents (our count) | Conversational and agentic, tools | **Authority: policy > user**; no dates | MIT | Harbor `tau3-bench` adapter (375 tasks, MCP sidecar); validated with Codex (GPT-5.2: 63.73 % vs 64.09 % for the parity agent) | Medium for authority; customer-service domain |
| Gaia2 / ARE ([arXiv 2509.17158](https://arxiv.org/abs/2509.17158), v2 2025-12-10; **vendor**: Meta; [HF](https://huggingface.co/datasets/meta-agents-research-environments/gaia2)) | Execution, search, **ambiguity** ("impossible, contradictory, or inherently ambiguous" scenarios), **adaptability** (environment changes), **time** | 800 scenarios (+320 augmented = 1,120) | Agentic, asynchronous events | Time flows; no authority | CC BY 4.0 | Harbor `gaia2-cli` mode (MCP sidecar). Its verifier differs from the official ARE one; parity was checked in native mode only | Medium |

Also seen, not assessed: AGORA ([2606.24526](https://arxiv.org/abs/2606.24526); real workplace archives, "inconsistent terminology, units, and time conventions"), EmailBench ([2609.31906](https://arxiv.org/abs/2609.31906)), DocOps ([2607.19865](https://arxiv.org/abs/2607.19865)), ClawsBench ([2604.05172](https://arxiv.org/abs/2604.05172); see §C).

### A3. Do any benchmarks give sources different authority levels?

Yes, but none on project documents, and none combine authority with dates.

- **Whose Facts Win?** (`schuster-2026-whosefacts`, v3 2026-04-17): synthetic source types; 13 open-weight models "prefer institutionally-corroborated information (e.g., government or newspaper sources) over information from people and social media. However, these source preferences can be reversed by simply repeating information from less credible sources." Code and data are public ([repo](https://github.com/JaSchuste/llm-source-preference), no licence file).
- **AuthorityBench** ([2603.25092](https://arxiv.org/abs/2603.25092), 2026-03-26): web-domain authority from PageRank, entity popularity, and RAGAuth (120 queries); "authority-guided filtering largely improves answer accuracy". No licence file in the repo.
- **ManyIH-Bench** ([2604.09443](https://arxiv.org/abs/2604.09443), v4 2026-09-04; "EMNLP 2026 Findings" per the authors): instructions at up to 12 privilege levels; 853 agentic tasks, 427 of them coding; "frontier models perform poorly (~40% accuracy)".
- **IH-Benchmark** ([2607.25987](https://arxiv.org/abs/2607.25987), 2026-07-28): system > user and user > tool; 37 models, compliance from 98.2 % to 20.5 %; "strong S>U compliance is not a reliable proxy for U>T robustness". This bears on I1.
- **τ-bench**: policy > user (above).
- **Not found** (searches of 2026-10-02): a benchmark mixing authority, validity dates and supersession over heterogeneous project documents, or separating event date from import date. This matches the registry's A2 finding 14 (2026-09-24).

**Flags.** MEMTRACK data not downloaded. SpecPath artifact not located. EvoCode-Bench's verifier leak is documented in its README; the Harbor issue it cites (#1960/#1961) was not opened. Harbor added `[verifier].environment_mode = "separate"` on 2026-05-14 (CHANGELOG). Licence conflict on MemoryAgentBench. The venue of τ-bench is unverified (OpenReview search failed).

**Verdict A:** no external benchmark can replace E2. Use FactConsolidation (SH/MH), an authority probe (Whose Facts Win) and EvoCode-Bench or SWE-Interact via Harbor as convergent-validity probes. Borrow the SpecPath design to build path variants of our own scenario.

---

## B. Graded task difficulty (H5 ablation)

| Benchmark | Difficulty signal | Size | Public | Cost or time | Harness |
|---|---|---|---|---|---|
| SWE-bench Verified ([HF](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified), card 2025-02-18; [annotations](https://cdn.openai.com/introducing-swe-bench-verified/swe-bench-annotation-results.zip)) | `difficulty` field: `<15 min fix` 194, `15 min - 1 hour` 261, `1-4 hours` 42, `>4 hours` 3. Annotation file: 1,699 screened samples × 3 annotators (93 in all), resolved by majority (1,591) or median (108). The definition of the labels sits in OpenAI's post, not read (403) | 500 | Yes | mini-SWE-agent runs on the [leaderboard](https://www.swebench.com/): $0.03 to $1.13 per instance across 38 runs, i.e. about $14 to $566 for a full pass (our computation) | Harbor `swebench-verified` |
| SWE-bench Pro ([arXiv 2509.16941](https://arxiv.org/abs/2509.16941), ICML 2026 per OpenReview; **vendor**: Scale AI; [HF V2](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) 2026-09-22) | No time labels. Size proxies: "107.4 lines of code across 4.1 files" on average; tags `issue_specificity` and `issue_categories`; **HARD-51** subset, "failed by at least two of five model families" | 1,865 in all; public v1 731 → **V2 642** (89 dropped); held-out and commercial sets private | Public set only | Paper analysis capped at 50 turns and $2 per task (≤ $1,284 per V2 pass at that cap, our computation) | Harbor task directories, a `locked_claude_code` agent, public GHCR images; harness MIT, task content under upstream licences |
| Terminal-Bench 2.0 ([arXiv 2601.11868](https://arxiv.org/abs/2601.11868), ICLR 2026; [tasks](https://github.com/laude-institute/terminal-bench-2), commit 2026-04-29) | Author label **easy 4 / medium 55 / hard 30**; `expert_time_estimate_min` median 60 (5 to 2,400) and `junior_time_estimate_min` median 240 (our tally of `task.toml`) | 89 | Yes, Apache-2.0 | Agent timeout median 900 s; 41.5 h of timeouts per serial pass (upper bound); no GPU | **Harbor**, the official harness ([repo](https://github.com/harbor-framework/harbor), v0.23.0, commit 2026-10-01): 45 named agents including `claude-code`, `codex`, `opencode`, `gemini-cli`, `mini-swe-agent`, `openhands`, `terminus-2` |
| Terminal-Bench 2.1 / 3.0 / 4.0 (`tbench-2026`) | 2.1 "fixes issues in 28 of the 89 tasks"; 3.0: 74 tasks, best "~34%"; 4.0 "removes saturated tasks" | — | Yes | — | Harbor Hub |
| METR HCAST ([arXiv 2503.17354](https://arxiv.org/abs/2503.17354), 2025-03-21) | Measured human time: 563 baselines, > 1,500 h, from 1 minute to more than 8 hours; agents succeed "70-80%" on tasks under 1 h and under 20 % above 4 h | 189 | **Mostly private**: "We release 11 example task families from HCAST, but we withhold the rest". The public repo ([METR/public-tasks](https://github.com/METR/public-tasks), MIT) has 31 tasks in 10 families | — | METR Task Standard via the Inspect bridge (not Harbor) |
| METR run data (`metr-public`, Time Horizon 1.1, commit 2026-03-05) | `human_minutes` per task | 228 tasks (HCAST 157, SWAA 66, RE-Bench 5), 24,008 runs | Data yes; HCAST tasks no | — | One scaffold per model on HCAST, so **no within-model harness comparison** (our check) |
| RE-Bench ([arXiv 2411.15114](https://arxiv.org/abs/2411.15114); ICML 2025 spotlight per OpenReview) | 8-hour expert attempts (71 attempts, 61 experts) | 7 environments | Yes, MIT | **H100 GPUs** in 6 of 7 manifests | METR standard |
| SWE-Lancer ([arXiv 2502.12115](https://arxiv.org/abs/2502.12115); ICML 2025 oral; **vendor**: OpenAI; [code](https://github.com/openai/preparedness/tree/main/project/swelancer)) | Upwork payout, $50 to $32,000 | Diamond public: 463 tasks (198 IC + 265 manager), $453,800 in all, median $500 (our sum of the CSV) | Yes, MIT | Heavy Docker images, Playwright tests, internet disabled | Harbor `swe-lancer-diamond` (463) |
| GDPval (`gdpval-2025`; ICLR 2026 per OpenReview; [HF](https://huggingface.co/datasets/openai/gdpval), updated 2026-02-10) | Average expert time "7 hours", up to "multiple weeks"; **no per-task time** in the public data | 1,320 tasks; gold 220 (5 per occupation × 44). Deliverables: 85 PDF, 65 XLSX, 64 DOCX, **17 PPTX**; 5 Project Management Specialist tasks (our tally) | Gold set public with expert deliverables and **rubrics**; no licence on the card | Grader "66% agreement with human expert graders… inter-rating agreement of 71%"; "12 out of 220 tasks" are ungradable. `evals.openai.com` responds (a JS app); the grader itself was not tested | No official harness; not in Harbor. [GDPval-AA v2.1](https://artificialanalysis.ai/evaluations/gdpval-aa) (third party, commercial, 2026-09) runs the 220 tasks with its Stirrup harness ("shell access and web browsing") and an LLM judge (pairwise Elo) |

**Our computation (SWE-bench Verified, mini-SWE-agent, best run: Claude 4.5 Opus high, 2026-02-17):** resolved 173/194 (89 %) easy, 195/261 (75 %) medium, 15/42 (36 %) 1–4 h, 1/3 above 4 h. The easy tier sits near the ceiling. In addition, OpenAI's audit of a subset of problems models often fail found at least 59.4 % of them flawed (`openai-2026-swebench`, registry note of 2026-09-24; not re-read because of the 403). Failures in the hard tiers may therefore mix difficulty with defects.

**Evidence on harness value versus difficulty.** It all stratifies by model capability or baseline success; nothing stratifies by task label.

- `kim-2025-scaling` (v3 HTML re-read): "tasks where single-agent performance already exceeds 45% accuracy experience negative returns from additional agents".
- Fan et al. ([2609.20804](https://arxiv.org/abs/2609.20804), 2026-09-17; SWE-bench Verified and TB 2.1): "Planning shifts from an accuracy scaffold for weaker models to a cost saver for stronger models, with little change in accuracy"; predefined tools help "models with weaker bash proficiency". The paper never uses the difficulty labels.
- ClawsBench ([2604.05172](https://arxiv.org/abs/2604.05172)): without scaffolding, native harnesses add "+4 to +29pp"; with full scaffolding the gap shrinks to ≤ 6 pp. "For more capable models, either scaffold alone lifts TSR from near-zero to ∼55–60%, and adding the second provides little additional gain."
- Anthropic Tool Search (`anthropic-advanced-tools`, **vendor**, internal test): Opus 4 "from 49% to 74%", Opus 4.5 "from 79.5% to 88.1%". The gain shrinks with the stronger model.
- Hardy et al. ([2610.00651](https://arxiv.org/abs/2610.00651), 2026-09-30; HAL and Harbor Index): "Task difficulty accounts for approximately 32.8% of variance". Adding similar tasks improves model-ranking reliability "by at most 0.097" when scaffold coverage dominates; pooling diverse benchmarks raises it "from 0.44 to 0.75".
- Not found: a published ablation of harness components across task-difficulty strata.

**Verdict B:** run the H5 ablation on Terminal-Bench 2.x and SWE-bench Verified via Harbor (labels plus minutes, cheap, all three CLIs), and add SWE-bench Pro HARD-51 for the hard end. Define "easy" per model by baseline pass rate (Kim) as well as by labels, and treat ceiling effects as a threat: TB 2.0 has only 4 "easy" tasks.

---

## C. Reusing third-party skills

**Effect sizes**

- SkillsBench ([2602.12670](https://arxiv.org/abs/2602.12670), **v4 2026-06-14**; lead author at BenchFlow, which builds benchmark infrastructure): 87 tasks, 8 domains, 18 model–harness configurations including Claude Code, Codex, Gemini CLI and OpenHands. Curated skills raise the pass rate "from 33.9% to 50.5% (+16.6 percentage points…)", with a range of "+4.1 to +25.7 pp" by configuration; 13 of 87 tasks get worse. **Self-generated skills** (written once with Anthropic's `skill-creator`) "land below the no-Skills baseline on all three configurations (−8.1 pp on Claude Code + Opus 4.7, −11.3 pp on Codex + GPT-5.5, −11.5 pp on Gemini CLI…)". The harness matters: Opus 4.7 scores 61.2 % with skills in Claude Code vs 53.1 % in OpenHands. *v1 (2026-02-13) reported 86 tasks, 11 domains, +16.2 pp: cite v4.*
- SWE-Skills-Bench ([2603.15401](https://arxiv.org/abs/2603.15401), 2026-03-16): 49 public skills on about 565 tasks. "39 of 49 skills yield zero pass-rate improvement, and the average gain is only +1.2%"; token overhead up to +451 %; three skills degrade results "due to version-mismatched guidance conflicting with project context".
- ClawsBench: skills raise the rate of unsafe actions ("skills alone yield UAR of 9–48%"); a meta-prompt counteracts this. Authors overlap with SkillsBench.
- Counter-example, skills optimized against an evaluator (`gepa-2026-skills`, re-read): skills learned with mini-SWE-agent and gpt-5-mini lift Claude Code with Haiku 4.5 from 79.3 % to 100 % (Bleve) and from 93.9 % to 98.5 % (Jinja); with Sonnet 4.5 "the pass rate saturated". This covers 2 repositories, from the project's own blog. Related: AGENTS.md files give no general gain and cost "over 20%" more (`gloaguen-2026-agentsmd`, now **v3 2026-09-29**).

**Skill retrieval and routing**

- SkillRouter ([2603.22455](https://arxiv.org/abs/2603.22455), v5 2026-07-20; Alibaba): about 80K skills derived from SkillsBench. "Hiding the skill body causes a 37-44 percentage point drop in routing accuracy", which challenges progressive disclosure by name and description. 74.0 % Hit@1; the routing gains carry over to task success, "with larger gains for more capable agents".
- SkillRet ([2605.05726](https://arxiv.org/abs/2605.05726)): 16,129 skills, 4,392 evaluation queries; fine-tuning adds 12.9 NDCG@10 points over the best prior retriever.
- SRA-Bench ([2604.24594](https://arxiv.org/abs/2604.24594)): 636 gold skills in a corpus of 26,262. Agents "load skills at similar rates, regardless of whether a gold skill is retrieved or whether the task actually requires" them.
- R3-Skill ([2606.03565](https://arxiv.org/abs/2606.03565)): measures set compatibility, beyond pairwise relevance.
- Li ([2601.04748](https://arxiv.org/abs/2601.04748), single author, technical report): selection accuracy stays "above 90%" up to 20 skills, then falls "to approximately 20% at |S| = 200" (GPT-4o-mini and GPT-4o); hierarchical routing helps.

**Marketplace security**

- Agent Skills in the Wild ([2601.10338](https://arxiv.org/abs/2601.10338), 2026-01-15): 31,132 skills analyzed out of 42,447 collected; "26.1% of skills contain at least one vulnerability"; exfiltration 13.3 %, privilege escalation 11.8 %, "5.2%" high severity. Skills bundling scripts are "2.12x more likely" to be vulnerable. Detector precision 86.7 %, recall 82.5 %.
- Malicious skills in the wild ([2602.06547](https://arxiv.org/abs/2602.06547), USENIX Security 2026 per the authors): 98,380 skills; 157 confirmed malicious, carrying 632 vulnerabilities; "over half… from a single threat actor"; all removed after disclosure.
- Snyk ToxicSkills ([blog](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/), 2026-02-05, **vendor**: Snyk sells scanners): 3,984 skills from ClawHub and skills.sh. "13.4% of all skills, or 534 in total" have a critical issue; 36.82 % (1,467) have at least one flaw of any severity; 76 confirmed malicious payloads; 8 still live at publication.
- Skill-Inject ([2602.20156](https://arxiv.org/abs/2602.20156)): 202 injection–task pairs, "up to 80% attack success rate with frontier models". Schmotz et al. ([2510.26328](https://arxiv.org/abs/2510.26328)): a "Don't ask again" approval "can carry over to closely related but harmful actions".

**Verdict C:** do not import third-party skills into the POC. The expected gain is small or negative unless the skill is curated and task-specific, and 13 to 37 % of marketplace skills are flagged. Keep the in-house skills (5 today), measure each by paired ablation, and keep the library small. If a router is ever needed, it should index skill bodies, not only descriptions.

---

## D. How builders establish representativeness and construct validity

**Reviews**

- Measuring what Matters ([2511.04703](https://arxiv.org/abs/2511.04703), NeurIPS 2025 D&B): 445 benchmarks, 29 reviewers. Eight recommendations: define the phenomenon; measure it and only it; "construct a representative dataset"; acknowledge reuse; prepare for contamination; use statistics; analyze errors; justify validity. Figures: "27.0% of reviewed benchmarks used convenience sampling"; random or stratified sampling in only 17.1 %; "16.0% used uncertainty estimates or statistical tests"; 53.4 % justify their validity.
- ABC ([2507.02825](https://arxiv.org/abs/2507.02825), NeurIPS 2025 D&B): *outcome validity* vs *task validity*. On τ-bench "a trivial agent… achieves a 38% success rate". In 2025, "an agent can score 100% on SWE-Lancer without resolving any tasks". Of 10 benchmarks checked, 7 have outcome-validity flaws and 7 task-validity flaws.
- BetterBench ([2411.12990](https://arxiv.org/abs/2411.12990), NeurIPS 2024 D&B): 46 practices; "most benchmarks do not report statistical significance". Salaudeen et al. ([2505.10573](https://arxiv.org/abs/2505.10573)): a validity framework drawn from psychometrics.
- `anthropic-2026-evals` (re-read): "20-50 simple tasks drawn from real failures is a great start"; "A good task is one where two domain experts would independently reach the same pass/fail verdict"; "Test both the cases where a behavior should occur and where it shouldn't."

**Builder practices**

| Practice | Example |
|---|---|
| Real artifacts | SWE-bench (GitHub issues); SpecPath (real PRs); SWE-EVO (release notes); MEMTRACK (top-down manual curation plus agent synthesis, "grounded in real world software development processes") |
| Sampling against a reference frame | GDPval: tasks cover O*NET work activities; occupations chosen by total wages within the top 9 GDP sectors; experts with "14 years" of experience on average, "an average of five human reviews (with a minimum of three)". TheAgentCompany ([2412.14161](https://arxiv.org/abs/2412.14161), NeurIPS 2025 D&B): tasks referenced to O*NET, 20 people, about 3,000 person-hours, screenshot proof that each evaluator works |
| Practitioner rating of realism | CRMArena ([2411.02305](https://arxiv.org/abs/2411.02305), NAACL 2025; **vendor**: Salesforce): ten experts; "90% of domain experts found the test environment to be Realistic or better" |
| Independent annotation | SWE-bench Verified: 3 annotations per sample, 93 annotators, majority or median rule (CSV above) |
| Blind re-solve | SWE-bench Pro V2: "529 problem statements were rewritten so that every graded assertion traces back to a sentence in the text… implemented blind by a second engineer" |
| Human baselines | HCAST (563 baselines); RE-Bench (61 experts) |
| Held-out sets against overfitting | HCAST withholds most tasks; SWE-bench Pro keeps held-out and commercial sets; canary strings (HCAST, GDPval, Terminal-Bench) |
| Continuous repair | TB 2.1 (28/89 tasks fixed, 31 %), SWE-bench Pro V2 (89/731 dropped, 12 %; 529 statements rewritten), τ³ (75+ fixes), EvoCode-Bench (results withdrawn). Even expert-built suites drop or fix a double-digit share of their tasks in one revision |

**Implications for the Valmerin scenario.** Proposed protocol, to be confirmed in an ADR:

1. **Define the construct.** Detect, classify, apply authority and dates, propagate to deliverables, escalate. Add an apophatic definition: what E2 does not measure (file parsing, formatting, French).
2. **Map content coverage.** Map C1–C7, R, I1 and E12 to the CONFLICTS and ContextConflict taxonomies and to the HumanEvalComm categories, and publish the empty cells.
3. **Ground each case in reality.** Attach at least one anonymized real occurrence from agency projects to each case. Build the second scenario by stratified sampling from a real corpus.
4. **Practitioner panel.** Three to five people outside the design rate the realism of each input and case, with a CRMArena-style threshold of 80 % "realistic". Rewrite the items below it.
5. **Blind re-solve.** Two practitioners derive the J1–J3 state from the inputs alone; disagreements with the ground truth reveal task-validity defects.
6. **Controls.** Do-nothing, "latest wins" and "escalate everything" agents must score low (ABC). Add non-conflicting updates to measure false positives.
7. **Path variants** (SpecPath). Build histories that end in the same final state but differ in order, the placement of the late import, or the repetition of a low-authority claim (Whose Facts Win).
8. **Convergent validity.** Rank 2–3 models on the scenario and on the §A probes, and investigate any divergence (Hardy et al.: pooling diverse benchmarks raises reliability).
9. **Overfitting.** Keep a held-out scenario by another author; add a canary string; never tune model v0 on the held-out scenario; report confidence intervals and an error analysis. If Harbor multi-step is used, set `environment_mode = "separate"` so `ground-truth/` stays outside the agent's container.

The scenario was translated into English on 2026-10-02 (scenario README), so the English-only probes apply. The French original can serve as a robustness variant.

**Verdict D:** a single hand-written scenario cannot prove representativeness. It can carry a documented content-validity argument (steps 1–6) plus held-out and convergent checks (8–9). That is what the 2025 reviews ask of benchmarks.

---

## Registry notes

- **Reused keys** (already registered): `hou-2024-wikicontradict`, `wu-2024-clasheval`, `cattan-2025-conflicts`, `contextconflict-2026`, `schuster-2026-whosefacts`, `gdpval-2025`, `harbor`, `tbench-2026`, `swebench-leaderboard`, `openai-2026-swebench` (not re-read, 403), `metr-public`, `kim-2025-scaling`, `anthropic-advanced-tools`, `anthropic-2026-evals`, `gepa-2026-skills`, `gloaguen-2026-agentsmd`.
- **Suggested updates:** `gdpval-2025` is an ICLR 2026 poster (OpenReview): level A, vendor flag kept, gold set now includes rubrics (HF 2026-02-10). `metr-2025-horizon` is a NeurIPS 2025 poster (OpenReview): level A. `gloaguen-2026-agentsmd` has a v3 dated 2026-09-29. `harbor`: commit of 2026-10-01, still 0.23.0, 45 named agents, separate verifier environments since 2026-05-14.

## Proposed source-registry rows

| Key | Reference | Date | Type | Level |
|---|---|---|---|---|
| hu-2026-memoryagentbench | Y. Hu, Y. Wang, J. McAuley — [Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions (MemoryAgentBench)](https://arxiv.org/abs/2507.05257) ; [dataset](https://huggingface.co/datasets/ai-hyz/MemoryAgentBench) | 2026 (ICLR) ; v4 2026-06-28 | Paper, benchmark | A |
| wu-2025-longmemeval | D. Wu et al. — [LongMemEval](https://arxiv.org/abs/2410.10813) ; [repo](https://github.com/xiaowu0162/LongMemEval) | 2025 (ICLR) | Paper, benchmark | A |
| wu-2026-longmemevalv2 | D. Wu et al. — [LongMemEval-V2](https://arxiv.org/abs/2605.12493) | 2026-05-12 | Preprint, benchmark | B |
| maharana-2024-locomo | A. Maharana et al. — [Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo)](https://aclanthology.org/2024.acl-long.747/) | 2024 (ACL) | Paper, benchmark | A |
| tavakoli-2026-beam | M. Tavakoli et al. — [Beyond a Million Tokens (BEAM)](https://iclr.cc/virtual/2026/poster/10006595) ; [repo](https://github.com/mohammadtavakoli78/BEAM) | 2026 (ICLR) | Paper, benchmark | A |
| he-2026-memoryarena | Z. He et al. — [MemoryArena](https://arxiv.org/abs/2602.16313) | 2026 (ICML) | Paper, benchmark | A |
| deshpande-2025-memtrack | D. Deshpande et al. (Patronus AI) — [MEMTRACK](https://arxiv.org/abs/2510.01353) | 2025-10-01 (SEA workshop, NeurIPS 2025) | Workshop paper, vendor benchmark | B |
| su-2024-conflictbank | Z. Su et al. — [ConflictBank](https://arxiv.org/abs/2408.12076) ; [NeurIPS poster](https://neurips.cc/virtual/2024/poster/97447) | 2024 (NeurIPS) | Paper, benchmark | A |
| ouyang-2025-hoh | J. Ouyang et al. — [HoH: outdated information in RAG](https://aclanthology.org/2025.acl-long.301/) | 2025 (ACL) | Paper, benchmark | A |
| nakshatri-2025-evolveqa | N. S. Nakshatri et al. — [When Facts Change: evolveQA](https://arxiv.org/abs/2510.19172) | 2025-10-22 | Preprint, benchmark | B |
| yuan-2026-confrag | Y. Yuan et al. — [Reasoning over Conflicting Web References (ConfRAG)](https://aclanthology.org/2026.acl-long.11/) | 2026 (ACL) | Paper, benchmark | A |
| yao-2026-authoritybench | Z. Yao, H. Zhang, K. Bi — [AuthorityBench](https://arxiv.org/abs/2603.25092) | 2026-03-26 | Preprint, benchmark | B |
| zhang-2026-manyih | J. Zhang et al. — [Many-Tier Instruction Hierarchy in LLM Agents (ManyIH-Bench)](https://arxiv.org/abs/2604.09443) | 2026-09-04 (v4 ; EMNLP 2026 Findings per the authors) | Paper, benchmark | A |
| mccauley-2026-ihbenchmark | C. McCauley, Z. Kan, J. Martin — [IH-Benchmark](https://arxiv.org/abs/2607.25987) | 2026-07-28 | Preprint, benchmark | B |
| yao-2024-taubench | S. Yao et al. — [τ-bench](https://arxiv.org/abs/2406.12045) | 2024-06-17 | Preprint, benchmark | B |
| barres-2025-tau2bench | V. Barres et al. — [τ²-bench](https://arxiv.org/abs/2506.07982) ; [repo (τ³ v1.0.1)](https://github.com/sierra-research/tau2-bench) | 2025-06-09 ; repo 2026-09-28 | Preprint, benchmark | B |
| shi-2026-tauknowledge | Q. Shi et al. — [τ-Knowledge](https://arxiv.org/abs/2603.04370) | 2026-03-04 | Preprint, benchmark | B |
| cuadron-2025-saber | A. Cuadron et al. — [SABER (τ-Bench Verified)](https://arxiv.org/abs/2512.07850) | 2025-11-26 | Preprint | B |
| froger-2025-gaia2 | R. Froger et al. (Meta) — [ARE: Scaling Up Agent Environments and Evaluations (Gaia2)](https://arxiv.org/abs/2509.17158) ; [dataset](https://huggingface.co/datasets/meta-agents-research-environments/gaia2) | 2025-09-21 (v2 2025-12-10) | Preprint, vendor benchmark | B |
| shen-2026-evocodebench | H. Shen et al. (UniPat AI) — [EvoCode-Bench](https://arxiv.org/abs/2605.24110) ; [repo, v2 results](https://github.com/UniPat-AI/EvoCodeBench) | 2026-05-22 ; repo 2026-06-25 | Preprint, benchmark | B |
| wu-2026-specpath | Y. Wu et al. — [SpecPath](https://arxiv.org/abs/2608.09799) | 2026-08-10 | Preprint | B |
| raghavendra-2026-sweinteract | M. Raghavendra et al. (Scale AI) — [SWE-Interact](https://arxiv.org/abs/2606.30573) ; [repo](https://github.com/scaleapi/SWE-Interact) | 2026-06-29 | Preprint, vendor benchmark | B |
| vijayvargiya-2026-ambigswe | S. Vijayvargiya et al. — [Ambig-SWE](https://arxiv.org/abs/2502.13069) | 2026 (ICLR) | Paper, benchmark | A |
| wu-2025-humanevalcomm | J. J. W. Wu, F. H. Fard — [HumanEvalComm](https://arxiv.org/abs/2406.00215) | 2025-01 (TOSEM) | Paper, benchmark | A |
| rakotonirina-2025-memorycode | N. C. Rakotonirina et al. — [From Tools to Teammates (MemoryCode)](https://arxiv.org/abs/2502.13791) | 2025 (ACL) | Paper, benchmark | A |
| orlanski-2026-slopcodebench | G. Orlanski et al. — [SlopCodeBench](https://arxiv.org/abs/2603.24755) | 2026-03-25 (v2 2026-05-07) | Preprint, benchmark | B |
| le-2025-sweevo | T. Le et al. — [SWE-EVO](https://arxiv.org/abs/2512.18470) | 2025-12-20 (v6 2026-05-22) | Preprint, benchmark | B |
| openai-swebench-verified | OpenAI, Princeton — [SWE-bench Verified dataset](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified) ; [annotation results](https://cdn.openai.com/introducing-swe-bench-verified/swe-bench-annotation-results.zip) | 2025-02-18 (HF card) | Dataset (vendor annotations) | B |
| deng-2025-swebenchpro | X. Deng et al. (Scale AI) — [SWE-Bench Pro](https://arxiv.org/abs/2509.16941) ; [V2 dataset](https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro) | 2026 (ICML) ; V2 2026-09-22 | Paper, vendor benchmark | A |
| merrill-2026-terminalbench | M. A. Merrill et al. — [Terminal-Bench](https://arxiv.org/abs/2601.11868) ; [2.0 tasks](https://github.com/laude-institute/terminal-bench-2) | 2026 (ICLR) | Paper, benchmark | A |
| rein-2025-hcast | D. Rein et al. (METR) — [HCAST](https://arxiv.org/abs/2503.17354) ; [public tasks](https://github.com/METR/public-tasks) | 2025-03-21 | Preprint, benchmark | B |
| wijk-2025-rebench | H. Wijk et al. (METR) — [RE-Bench](https://arxiv.org/abs/2411.15114) ; [repo](https://github.com/METR/RE-Bench) | 2025 (ICML) | Paper, benchmark | A |
| miserendino-2025-swelancer | S. Miserendino et al. (OpenAI) — [SWE-Lancer](https://arxiv.org/abs/2502.12115) ; [code](https://github.com/openai/preparedness/tree/main/project/swelancer) | 2025 (ICML) | Paper, vendor benchmark | A |
| aa-2026-gdpvalaa | Artificial Analysis — [GDPval-AA v2.1](https://artificialanalysis.ai/evaluations/gdpval-aa) | 2026-09 | Benchmark (third-party evaluator, commercial) | B |
| fan-2026-harnessdesign | R.-Z. Fan et al. — [An Empirical Study of Harness Design for Coding Agents](https://arxiv.org/abs/2609.20804) | 2026-09-17 | Preprint | B |
| li-2026-clawsbench | X. Li et al. — [ClawsBench](https://arxiv.org/abs/2604.05172) | 2026-04-06 | Preprint, benchmark | B |
| hardy-2026-reliability | M. Hardy et al. — [Agent Evaluation Reliability](https://arxiv.org/abs/2610.00651) | 2026-09-30 | Preprint | B |
| li-2026-skillsbench | X. Li et al. (BenchFlow et al.) — [SkillsBench](https://arxiv.org/abs/2602.12670) | 2026-06-14 (v4 ; v1 2026-02-13) | Preprint, benchmark | B |
| han-2026-sweskillsbench | T. Han et al. — [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | 2026-03-16 | Preprint, benchmark | B |
| zheng-2026-skillrouter | Y. Zheng et al. (Alibaba) — [SkillRouter](https://arxiv.org/abs/2603.22455) | 2026-07-20 (v5) | Preprint | B |
| kang-2026-skillret | R. Kang, H. Cho, Y. Kim — [SkillRet](https://arxiv.org/abs/2605.05726) | 2026-05-07 (v3 2026-09-01) | Preprint, benchmark | B |
| su-2026-srabench | W. Su et al. — [Skill Retrieval Augmentation for Agentic AI (SRA-Bench)](https://arxiv.org/abs/2604.24594) | 2026-04-27 | Preprint, benchmark | B |
| wang-2026-r3skill | Z. Wang et al. — [Skill Is Not Document (R3-Skill)](https://arxiv.org/abs/2606.03565) | 2026-06-02 (v5 2026-08-04) | Preprint, benchmark | B |
| li-2026-skillscaling | X. Li — [When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail](https://arxiv.org/abs/2601.04748) | 2026-01-08 (v2 2026-01-14) | Preprint (single author) | B |
| liu-2026-skillswild | Y. Liu et al. — [Agent Skills in the Wild](https://arxiv.org/abs/2601.10338) | 2026-01-15 | Preprint | B |
| liu-2026-maliciousskills | Y. Liu et al. — ["Do Not Mention This to the User": Malicious Agent Skills in the Wild](https://arxiv.org/abs/2602.06547) | 2026 (USENIX Security, per the authors) | Paper | A |
| snyk-2026-toxicskills | L. Beurer-Kellner et al. (Snyk) — [ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) | 2026-02-05 | Vendor blog | C |
| schmotz-2026-skillinject | D. Schmotz et al. — [Skill-Inject](https://arxiv.org/abs/2602.20156) | 2026-02-23 | Preprint, benchmark | B |
| schmotz-2025-skillsinjection | D. Schmotz, S. Abdelnabi, M. Andriushchenko — [Agent Skills Enable… Trivially Simple Prompt Injections](https://arxiv.org/abs/2510.26328) | 2025-10-30 | Preprint | B |
| bean-2025-constructvalidity | A. M. Bean et al. — [Measuring what Matters](https://arxiv.org/abs/2511.04703) | 2025 (NeurIPS D&B) | Paper (systematic review) | A |
| zhu-2025-abc | Y. Zhu et al. — [Establishing Best Practices for Building Rigorous Agentic Benchmarks (ABC)](https://arxiv.org/abs/2507.02825) | 2025 (NeurIPS D&B) | Paper | A |
| reuel-2024-betterbench | A. Reuel et al. — [BetterBench](https://arxiv.org/abs/2411.12990) | 2024 (NeurIPS D&B) | Paper | A |
| salaudeen-2025-validity | O. Salaudeen et al. — [Measurement to Meaning](https://arxiv.org/abs/2505.10573) | 2025-05-13 (v4 2025-06-26) | Preprint | B |
| huang-2025-crmarena | K.-H. Huang et al. (Salesforce) — [CRMArena](https://arxiv.org/abs/2411.02305) | 2025 (NAACL) | Paper, vendor benchmark | A |
| xu-2025-theagentcompany | F. F. Xu et al. — [TheAgentCompany](https://arxiv.org/abs/2412.14161) | 2025 (NeurIPS D&B) | Paper, benchmark | A |

Venues: from arXiv comments or OpenReview records (ICLR, ICML, NeurIPS), or from the ACL Anthology.
