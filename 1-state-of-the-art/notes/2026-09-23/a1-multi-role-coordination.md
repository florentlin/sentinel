# Multi-role coordination of AI agents on a project: shared awareness of progress vs. isolation and context optimization of each agent

*Research notes A1 — 2026-09-23. Scope: mechanisms and evidence (the tool catalog is handled by another researcher).*
*Source types: `[peer-reviewed]`, `[preprint]`, `[benchmark]`, `[official docs]`, `[vendor blog]`, `[community]`. "(vendor figure)" = self-reported metric, not replicated. "(via excerpt)" = page inaccessible from the research environment (proxy blocking arxiv.org, huggingface.co, openreview.net, cognition.ai/.com, cursor.com, research.google, developers.openai.com, simonwillison.net): content read via search-engine excerpts, GitHub README or mirror → to be re-verified against the primary source before citing in the paper. Web search budget exhausted at the end of the research.*

## Q1. What multi-agent architectures exist, and what does the empirical data say about their performance, cost and failure modes?

### Takeaway
The 2025-2026 data converge. Multi-agent pays off on parallelizable, read-oriented tasks (research, review, exploration), at the cost of 3 to 15× more tokens. It degrades sequential and write-coupled tasks: −39 to −70% in sequential planning, −30% when two agents code peer-to-peer. What holds up in production is hierarchical and shallow: planner/orchestrator → isolated workers that do not talk to each other, one "writer" per zone, a separate verification. Flat peer-to-peer, blackboard and role pipelines have no solid evidence in software engineering.

### Cited Findings

**Controlled comparison of architectures**
- Kim et al. compare a single agent with 4 MAS topologies: *independent* (parallel without communication), *centralized* (orchestrator), *decentralized* (peer-to-peer) and *hybrid*. The evaluation covers 6 benchmarks (BrowseComp-Plus, PlanCraft, SWE-bench Verified, Terminal-Bench, Workbench, Finance Agent) with GPT-5, Gemini 2.x and Claude Sonnet — [agent-scaling (README), Kim et al., Google Research / MIT Media Lab, 2025-12](https://github.com/ybkim95/agent-scaling) `[preprint]`.
- Results — [Towards a Science of Scaling Agent Systems, arXiv 2512.08296, Dec. 2025](https://arxiv.org/abs/2512.08296) (via excerpt) `[preprint]`:
  - centralized: +80.9% on parallelizable tasks (financial reasoning);
  - decentralized: better on dynamic web navigation (+9.2% vs +0.2%);
  - **all** MAS variants degrade sequential reasoning by 39 to 70%;
  - error amplification: 17.2× for independent agents vs 4.4× with centralized coordination;
  - a predictive model (efficiency, overhead, error amplification, redundancy) reaches R² = 0.513 in cross-validation and predicts the best strategy for 87% of held-out configurations.
- Contradictory status: one excerpt announces publication in *Nature Machine Intelligence* under the title "Beyond more agents: quantifying when multi-agent collaboration benefits large language model agents". The README says "under revision" — [README](https://github.com/ybkim95/agent-scaling) vs [Google Research blog](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) (via excerpt).

**Orchestrator/workers**
- Anthropic research system — [How we built our multi-agent research system, Hadfield et al., Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) `[vendor blog]`:
  - a lead (Claude Opus 4) plans, launches 3–5 subagents (Sonnet 4) in parallel, then a citation agent;
  - +90.2% vs single-agent Opus 4 on an internal eval (vendor figure);
  - ~15× the tokens of a chat (a single agent: ~4×); token usage explains 80% of the performance variance on BrowseComp;
  - explicit effort rules: simple query = 1 agent and 3–10 calls; comparison = 2–4 subagents; complex task = 10+.
- Same source, poor candidates: tasks where all agents must share the same context, tasks with heavy dependencies, "most coding tasks" (fewer truly parallel subtasks than in research), real-time coordination. Synchronous execution (the lead waits for all its subagents) is a bottleneck, but asynchronous execution raises problems of state consistency and error propagation.
- Anthropic 2026 guidance — [When to use multi-agent systems (and when not to), Cara Phillips et al., Claude blog, 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) `[vendor blog]`:
  - multi-agent beats a single agent in only 3 cases: context polluted by subtasks, parallelizable tasks, specialization (e.g. >20 tools or disjoint tool domains);
  - "3–10× more tokens than single-agent approaches for equivalent tasks";
  - teams spend months on a MAS before discovering that a better single-agent prompt is enough.
- The 15× vs 3–10× gap comes from different bases (vs a chat in 2025, vs a single agent in 2026): this is not a contradiction.

**Single agent / single writer**
- Cognition 2025 — [Don't Build Multi-Agents, Walden Yan, Cognition, 2025-06-12](https://cognition.ai/blog/dont-build-multi-agents) `[vendor blog]` (page blocked; wording from the public version, not re-verified word for word):
  - two principles: "Share context, and share full agent traces, not just individual messages" and "Actions carry implicit decisions, and conflicting decisions carry bad results";
  - Flappy Bird example: two subagents produce a background and a bird of incompatible styles;
  - recommendation: a linear single-thread agent, plus a compression model for very long tasks.
- Cognition 2026 revises without retracting — [Multi-Agents: What's Actually Working, Walden Yan, Cognition, 2026-04-22](https://cognition.com/blog/multi-agents-working) (via excerpt) `[vendor blog]`:
  - what works: "multiple agents contribute intelligence to a task while writes stay single-threaded";
  - 3 patterns: *Code-Review-Loop*; *Smart Friend* (a frontier model consulted by a primary agent); *map-reduce-and-manage* (the manager splits, the children execute, the manager synthesizes);
  - Devin Review, a fresh-context generator/verifier loop on Devin's PRs, finds ~2 bugs per PR, ~58% of them severe (vendor figure).

**Massively parallel hierarchical vs flat**
- Cursor — [Scaling long-running autonomous coding, Wilson Lin, Cursor, Jan. 2026](https://cursor.com/blog/scaling-agents) (via excerpt; relayed by [Simon Willison, 2026-01-19](https://simonwillison.net/2026/Jan/19/scaling-long-running-autonomous-coding/)) `[vendor blog]`:
  - flat coordination via a shared file + locks: locks held too long or never released; "twenty agents slowing down to the effective throughput of two or three";
  - optimistic concurrency control next: "risk-averse" agents that make small, safe changes; nobody takes on the hard problems or end-to-end implementation; the work goes around in circles (churn);
  - chosen architecture: planners (recursive, with sub-planners) create the tasks; workers execute them without coordinating with each other and push their changes; a judge decides whether to continue; each cycle restarts fresh to counter drift and tunnel vision;
  - results (vendor figures): a web browser from scratch in ~1 week (>1M LOC, ~1,000 files); a Solid→React migration in 3+ weeks (+266K/−193K);
  - GPT-5.2 judged best for long-running autonomy (less drift).
- At peak, about 2,000 simultaneous agents and thousands of commits per hour for a week (vendor figure) — [Wilson Lin on FastRender, Simon Willison, 2026-01-23](https://simonwillison.net/2026/Jan/23/fastrender/) (via excerpt) `[community]`.
- Anthropic C compiler — [Building a C compiler…, Nicholas Carlini, Anthropic, 2026-02-05](https://www.anthropic.com/engineering/building-c-compiler) `[vendor blog]`:
  - 16 Claude instances in parallel, **without an orchestrator**: each picks its task, clones an upstream repo and pushes;
  - lock files in `current_tasks/` prevent duplicated work; "Merge conflicts are frequent, but Claude is smart enough to figure that out";
  - ~2,000 sessions over 2 weeks, ~$20,000 in API costs, 2B input tokens and 140M output tokens (vendor figures);
  - result: ~100,000 lines of Rust that compile Linux 6.9 (x86, ARM, RISC-V);
  - on the monolithic task "compile the kernel", all agents stumble on the same bug and parallelism drops to zero; fix: GCC as an oracle to split debugging file by file.

**Peer-to-peer**
- CooperBench places two peer agents in the same repo, each with a feature that is implementable on its own but potentially conflicting; communication (Redis) and git are optional. Result: a "curse of coordination", −30% success on average vs a single agent doing both features — [CooperBench: Why Coding Agents Cannot be Your Teammates Yet, Khatua, Zhu et al. (Stanford, SAP Labs), arXiv 2601.13295, Jan. 2026](https://arxiv.org/abs/2601.13295) (via excerpt) `[benchmark]`.
- The README version differs: 652 tasks (vs 600), ~25% success in cooperation, i.e. ≈ −50% vs solo, and a 3rd "Team" setting (lead + shared task list + shared scratchpad). The figures therefore depend on the version — [README](https://github.com/cooperbench/CooperBench).

**Separate roles**
- TeamBench — [TeamBench: Evaluating Agent Coordination under Enforced Role Separation, arXiv 2605.07073, May 2026](https://arxiv.org/abs/2605.07073) (via excerpt); [README](https://github.com/ybkim95/TeamBench) `[benchmark]`:
  - three roles: Planner (reads the spec, does not edit), Executor (edits, does not read the whole spec), Verifier (reads spec and workspace read-only, certifies);
  - separation enforced by Docker containers with disjoint mounts; 851 templates, 931 instances;
  - pass rates are statistically identical with "prompt-only" separation and with OS-enforced separation, but the Verifier tries 3.6× more often to edit the Executor's code in prompt-only;
  - Verifiers approve 49% of submissions that fail the deterministic grader; removing the Verifier **improves** the mean partial score;
  - the team helps when the single agent struggles, and hurts when it already succeeds.
- Anthropic: "Agents specialized by software development role (planner, implementer, tester, reviewer) spent more tokens on coordination than on actual work". Rule: "divide work by what context it requires, not by what kind of work it is". Exception: the *verification subagent*, because "verification requires minimal context transfer by nature" — [Claude blog, 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) `[vendor blog]`.
- Historical counterpoint: MetaGPT (roles PM/Architect/Engineer/QA + SOP) reported 85.9% / 87.7% Pass@1 on HumanEval/MBPP and an executability of 3.75 vs 2.25 for ChatDev (scale 1–4). These results date from 2023 models, against weak baselines — [MetaGPT, Hong et al., ICLR 2024 (oral)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6507b115562bb0a305f1958ccc87355a-Abstract-Conference.html) (via excerpt) `[peer-reviewed]`.

**Blackboard and pub/sub**
- MetaGPT uses a shared message pool in publish-subscribe: each role subscribes to upstream action types and acts only when a matching message arrives — same source.
- Blackboard where agents of varied roles share all the information: competitive performance vs state-of-the-art static and dynamic MAS, with fewer tokens — [Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture, arXiv 2507.01701, July 2025](https://arxiv.org/abs/2507.01701) (via excerpt) `[preprint]`.
- "Announcement-based" blackboard: an agent posts a request, and the agents watching the board decide for themselves whether they can contribute (vs a master–slave that assigns). Presented as "scalable and generalizable" — [LLM-Based Multi-Agent Blackboard System for Information Discovery in Data Science, arXiv 2510.01285, Oct. 2025](https://arxiv.org/abs/2510.01285) (via excerpt) `[preprint]`.

**Event log**: found at the platform level. Claude Managed Agents gives each agent a "session thread", "a context-isolated event stream"; Gas Town logs to `.events.jsonl` (cf. Q3). No comparative study found.

**Failure taxonomy (MAST)**
- MAST identifies 14 failure modes in 3 categories, across 7 frameworks including ChatDev, MetaGPT and Magentic-One, with κ = 0.88 — [Why Do Multi-Agent LLM Systems Fail?, Cemri et al., UC Berkeley, arXiv 2503.13657 / NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121528) (percentages via [Augment Code summary](https://www.augmentcode.com/guides/why-multi-agent-llm-systems-fail-and-how-to-fix-them)) `[peer-reviewed]`:
  - Specification Issues: 41.77%;
  - Inter-Agent Misalignment: 36.94%;
  - Task Verification: 21.30%.
- Inconsistencies to note:
  - >1,000 annotated traces according to the README vs 1,642 according to a summary — [MAST README](https://github.com/multi-agent-systems-failure-taxonomy/MAST);
  - the verification subcategories cited (6.2 + 8.2 + 9.1 = 23.5%) do not add up to 21.30%;
  - the title "79% of multi-agent failures are specification problems" actually adds Specification and Misalignment — [Forkast](https://forkast.news/79-of-multi-agent-failures-are-specification-problems-and-the-new-protocol-stack-isnt-solving-that-layer/) `[community]`.

### Inferences
- Two axes predict the gain: read vs write, and parallelizable vs sequential.
  - Read × parallelizable (research, review, competing hypotheses): multi-agent is cost-effective.
  - Write × coupled (the code of a single module): a single writer; the other agents contribute "intelligence" (review, advice) without acting.
- Carlini (flat, 16 agents, success) and Cursor (flat, 20 agents, failure) do not contradict each other. In Carlini's setup, a test suite and an oracle (GCC) split the work from the outside; in Cursor's, the agents had to negotiate responsibility through a shared state. Flat works when an external oracle partitions the work.
- 2026 architectural convergence: shallow hierarchy + isolation + verification. It shows up in Cursor's planners/workers/judge, Cognition's map-reduce-and-manage, Managed Agents' one-level delegation and Codex's default `max_depth` = 1.
- For multi-role agency projects, roles are worth more as **verification lenses** (QA, security review, design critique, all with fresh context) than as **pipeline stages** that hand work to each other (TeamBench, Anthropic 2026, MAST).

### Gaps
- No controlled comparison of blackboard / pub-sub / event log vs orchestrator on software engineering tasks. Exact figures of 2510.01285 not verified.
- Kim et al.'s "capability saturation" threshold (~45% single-agent success, beyond which coordination adds nothing): cited from memory, not re-verified.
- Actual quality of Cursor's output (the browser) not independently evaluated in the sources consulted.
- Results of CooperBench's "Team" setting not found. *Who&When* (automatic failure attribution, ICML 2025) not consulted.

## Q2. How can state be shared without sharing the whole context, and what evidence of effectiveness is there?

### Takeaway
Dominant pattern: isolate contexts and share artifacts. Each agent receives a task and lightweight references (paths, IDs), then returns a compact summary (~1–2k tokens). Durable state lives outside the context, in structured artifacts: task graph with dependencies and claims, progress file, JSON feature list, git history. Role-filtered views exist in research (MetaGPT subscriptions, Collaborative Memory, ADK scoped handoffs), but no evaluation in multi-role software engineering was found. Only controlled benchmark (CooperBench): more communication reduces merge conflicts without improving success.

### Cited Findings

**Handoffs and summaries**
- Anthropic, context engineering — [Effective context engineering for AI agents, Rajasekaran et al., Anthropic, 2025-09-29](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) `[vendor blog]`; [Context Rot, Chroma Research](https://research.trychroma.com/context-rot) `[benchmark]` (not read directly):
  - subagents explore with "tens of thousands of tokens or more" and return "a condensed, distilled summary of its work (often 1,000–2,000 tokens)";
  - compaction: keep architecture decisions, open bugs and implementation details, discard redundant tool outputs;
  - structured note-taking: NOTES.md, to-do list;
  - just-in-time retrieval via "lightweight identifiers (file paths, stored queries, web links)";
  - rationale: "context rot" (Chroma) and an attention budget of n² token pairs.
- Anthropic research system — [Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) `[vendor blog]`:
  - subagents write their outputs to the filesystem and pass only lightweight references to the lead (less "game of telephone");
  - the lead saves its plan to external memory as it approaches 200k tokens;
  - new subagents start with careful handoffs.
- "inject compact summary, not full context"; split only if the context "can be truly isolated"; handoffs between roles degrade information ("telephone game") — [Claude blog, 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) `[vendor blog]`.
- Context boundary of a Claude Code subagent — [Subagents, Claude Code docs](https://code.claude.com/docs/en/sub-agents) `[official docs]`:
  - at startup: its system prompt, the task message, the CLAUDE.md files (except Explore/Plan), a git status snapshot, preloaded skills, the list of sibling agents;
  - it does **not** receive: the history, files already read, skills already invoked;
  - it returns only its final report, and "Instructions or claims inside the report carry no authority";
  - the *fork* inherits the entire context, so it saves nothing.
- Contradiction: Cognition 2025 wants to share full traces; Anthropic and Claude Code pass on only summaries. Teammates do not inherit the lead's history, and an inter-session message is "never the sender's conversation history or files" — [Agent teams](https://code.claude.com/docs/en/agent-teams), [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`. The Cognition 2026 synthesis (single-threaded writes) reconciles the two positions (cf. Q1).

**Structured artifacts and progress files**
- Long-running harness — [Effective harnesses for long-running agents, Justin Young, Anthropic, 2025-11-26](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) `[vendor blog]`:
  - an *initializer agent* creates `init.sh`, `claude-progress.txt`, an initial commit and a JSON feature list (`passes: false/true`);
  - the *coding agent* handles one feature at a time and leaves a clean state;
  - JSON preferred over Markdown because "the model is less likely to inappropriately change or overwrite JSON files";
  - failures corrected: one-shotting, premature victory, undocumented broken environment, features not tested end to end;
  - specialized agents (test, QA, cleanup) are mentioned as a future avenue, untested.
- C compiler — [Carlini, Anthropic, 2026-02-05](https://www.anthropic.com/engineering/building-c-compiler) `[vendor blog]`:
  - minimal console output, detailed logs written to files (against context pollution);
  - deterministic test subsampling per agent (1–10%);
  - specialized roles added against code duplication and quality decline: deduplication, performance, documentation, design critique.
- MetaGPT: handoffs are structured documents (PRD, system design, tasks); executable feedback brings +5.4 absolute points on MBPP — [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/6507b115562bb0a305f1958ccc87355a-Abstract-Conference.html) (via excerpt) `[peer-reviewed]`.

**Task graphs**
- Claude Code agent teams — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]`:
  - shared task list (pending / in progress / completed) with dependencies: a blocked task cannot be claimed, and unblocks automatically;
  - claiming is protected by file locking; 5–6 tasks per teammate recommended;
  - local storage in `~/.claude/tasks/{team}/`;
  - known limitation: "Task status can lag". A teammate forgets to close a task and its dependents stay blocked.
- Beads — [Beads README](https://github.com/steveyegge/beads) `[community]`:
  - versioned dependency graph, Dolt backend; the export `.beads/issues.jsonl` is "not the source of truth";
  - link types `blocks`, `parent-child`, `relates-to`, `duplicates`, `supersedes`, `replies-to`;
  - `bd ready` (tasks without blockers), atomic `--claim`, hashed IDs against merge collisions, "message" type with threads;
  - "semantic memory decay" that summarizes closed tasks;
  - promise: replace markdown plans and put an end to "agent amnesia" (claims, no evaluation).
- Gas Town: convoys (tracked batches of beads), molecules (TOML workflows), hooks (persistent git worktrees per agent), mail injected at startup, and `gt seance` to query a predecessor's session via its `.events.jsonl` logs — [Gas Town README](https://github.com/steveyegge/gastown) `[community]`.

**Role-filtered views (projections)**
- MetaGPT: per-role subscription limits what each agent reads (cf. Q1).
- Collaborative Memory — [Collaborative Memory, arXiv 2505.18279, May 2025](https://arxiv.org/abs/2505.18279) (via excerpt) `[preprint]`:
  - two-tier memory, private and shared;
  - asymmetric and evolving access controls, encoded as bipartite user–agent–resource graphs;
  - read policies "project existing memory fragments into filtered transformed views"; write policies decide on retention and sharing.
- Google ADK: working context is "a compiled view over a richer stateful system". Sessions, memory and artifacts are the sources; processors form the compilation pipeline; "scoped multi-agent handoffs" limit what each subagent sees — [Architecting efficient context-aware multi-agent framework for production, Google Developers Blog, ~Dec. 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) (via excerpt; estimated date) `[vendor blog]`.
- G-Memory: hierarchy of three graphs (insight, query, interaction) inspired by organizational memory theory; bidirectional traversal retrieves generic insights and condensed trajectories — [arXiv 2506.07398, June 2025](https://arxiv.org/abs/2506.07398) (via excerpt) `[preprint]`. See also MIRIX — [arXiv 2507.07957](https://arxiv.org/abs/2507.07957) `[preprint]`.
- "Computer architecture" perspective: I/O–cache–memory hierarchy for multi-agent memory; two protocol gaps, cache sharing between agents and structured access control — [Multi-Agent Memory from a Computer Architecture Perspective, arXiv 2603.10062, March 2026](https://arxiv.org/abs/2603.10062) (via excerpt) `[preprint]`. Related title not read: [Governed Shared Memory for Multi-Agent LLM Systems, arXiv 2606.24535](https://arxiv.org/abs/2606.24535).
- Per-role memory in Claude Code: a subagent's `memory` field (user / project / local scope) injects the first 200 lines (25 KB max) of its `MEMORY.md` — [Subagents docs](https://code.claude.com/docs/en/sub-agents) `[official docs]`.

**Communication volume**
- CooperBench: up to 20% of the budget goes to communication; this reduces merge conflicts without improving success — [CooperBench README](https://github.com/cooperbench/CooperBench) `[benchmark]`.
- Claude Code offers no broadcast ("To reach everyone, send one message per recipient"). When a teammate finishes, an idle notification containing its final response is sent to the lead — [Agent teams docs](https://code.claude.com/docs/en/agent-teams). Inter-session messages are text-only, rate-limited and deduplicated, with a queue of at most 50 messages — [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`.

### Inferences
- Shared awareness of progress is better held in a structured external state (task graph + statuses + claims + git) than in dialogue. Each context receives only a projection of it.
- It is better to derive status from verifiable signals (green tests, merged PR, `passes: true` after testing) than from self-reporting. Three findings justify this: statuses lag (Claude Code), commitments are not kept (CooperBench), LLM verifiers are complacent (TeamBench).
- Formats: JSON or a typed schema for machine state (the model rewrites it less), short prose for decisions, references rather than copies.
- A role view is a plausible hypothesis, built on existing building blocks, but **not demonstrated**: an avenue for the POC. Examples: PM = status and risks; dev = task, interfaces and applicable decisions; QA = acceptance criteria.

### Gaps
- No empirical evaluation found for ADRs, tickets or role-filtered views in software engineering MAS. No measurement of Beads' effect.
- Task Master, ccpm, Spec Kit, BMAD and GitHub issues as a task graph were not examined here (tool catalog); no independent evaluation seen.
- Optimal size and format of a handoff summary: only Anthropic's heuristic exists (1–2k tokens).

## Q3. What native primitives do platforms offer (as of 2026-09), and how do they handle inter-agent communication and context boundaries?

### Takeaway
All platforms ship star-shaped (hub-and-spoke) subagents: isolated context, return of a summary. Peer messaging and shared task lists exist, but remain experimental or constrained: Claude Code agent teams still experimental, `max_depth` = 1 by default in Codex, single-level delegation in Claude Managed Agents. File isolation relies on git worktrees, enabled by default in Codex since Sept. 2026. A2A v1.0 (March 2026) standardizes communication between agents from different vendors and treats them as opaque (no shared memory).

### Cited Findings
- **Claude Code, official overview** — [Run agents in parallel, Claude Code docs (accessed 2026-09-23)](https://code.claude.com/docs/en/agents) `[official docs]`. Five modes:
  - subagents;
  - agent view (`claude agents`, research preview);
  - agent teams (experimental, disabled by default);
  - projects (public beta Pro/Max): parallel cloud threads that share repos, instructions and project memory;
  - dynamic workflows: a script launches many subagents and cross-checks their results.

  In addition: worktrees, cross-session messaging and `/batch` (5 to 30 subagents isolated in worktrees, one PR each). "Agent teams don't isolate teammates in worktrees": files must be partitioned by hand.
- **Claude Code, subagents** — [Subagents docs](https://code.claude.com/docs/en/sub-agents) `[official docs]`:
  - context boundary described in Q2;
  - nesting up to 3 levels (configurable), 20 concurrent subagents by default;
  - a named subagent is addressable via `SendMessage`, so subagents can talk to each other;
  - resumption with full history; `isolation: worktree`;
  - tools, model, hooks and memory defined per subagent.
- **Claude Code, agent teams** — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]`:
  - components: lead, teammates, shared task list, mailbox (one JSON file per agent under `~/.claude/teams/{team}/inboxes/`);
  - each teammate loads CLAUDE.md, MCP, skills and the spawn prompt, but not the lead's history;
  - automatic message delivery;
  - `TeammateIdle` / `TaskCreated` / `TaskCompleted` hooks: an exit 2 blocks the action and sends back feedback;
  - limits: no resumption of in-process teammates, one team per session, no nested teams, fixed lead;
  - advice: 3–5 teammates ("Three focused teammates often outperform five scattered ones"); start with research or review, without writing code.
- **Claude Code, cross-session messaging** (v2.1.224+) — [Cross-session messaging docs](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`:
  - `ListAgents` + `SendMessage` between independent sessions: local socket on the same machine, Remote Control for other machines and the cloud;
  - text only, read between two tool calls;
  - a message is never consent, cannot change the configuration and causes no command to be executed;
  - `accept` / `hold` / `refuse` inbound policy; max size ~1M characters; anti-loop protections.
- **Claude Managed Agents** (API, beta `managed-agents-2026-04-01`) — [Multiagent orchestration, Claude Platform docs](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) `[official docs]`:
  - a coordinator and a roster of agents;
  - shared sandbox, filesystem and credentials, but each agent runs in its own "session thread" (a persistent, context-isolated event stream): "Tools, MCP servers, and context are not shared";
  - single-level delegation, ≤ 20 unique agents in the roster, ≤ 25 concurrent threads;
  - an "advisor" entry: a model consulted mid-turn.
- **Codex** — [Codex docs "Subagents" (mirror)](https://doc.jarvisuni.com/openai/codex/subagents) (via excerpt; developers.openai.com blocked) `[official docs, indirect]`; [Use subagents and custom agents in Codex, Simon Willison, 2026-03-16](https://simonwillison.net/2026/Mar/16/codex-subagents/) `[community]`:
  - subagents launched only on explicit user request;
  - built-in agents `default`, `worker` (execution) and `explorer` (read);
  - tools `spawn_agent`, `followup_task`, `send_message`; hierarchical paths (`/root/reviewer/tester`);
  - by default, `agents.max_threads` = 6 and `agents.max_depth` = 1.

  One excerpt also states "no fixed limit on tree depth", probably about the Responses API multi-agent guide: contradiction to be resolved.
- **Codex, releases** — [openai/codex releases](https://github.com/openai/codex/releases/tag/rust-v0.156.0) `[official docs]`:
  - rust-v0.156.0 (Sept. 22; GitHub does not show the year, consistent with 2026): "multi-agent V2 tools", "Move V2 agent message delivery into `AgentControl`", "Allow subagents to request MCP elicitation input", an "agent command center" (tasks, token estimate), and "worktree support is now enabled by default";
  - rust-v0.154.0 (≈ Sept. 9): experimental worktrees via `--worktree` / `/worktree`.
- **OpenCode** — [agents.mdx, OpenCode docs](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/agents.mdx) `[official docs]`:
  - *primary* agents (Build, Plan; Tab to switch) and *subagents* (General, Explore, Scout; invoked automatically based on their description, or by @mention);
  - each subagent creates a child session, navigable from the parent; with no setting, it inherits the primary's model;
  - hidden system agents for compaction, titles and summaries;
  - per-agent permissions (`tools` is deprecated).
- **oh-my-openagent (formerly oh-my-opencode)** — [README](https://github.com/code-yeongyu/oh-my-opencode) `[community]`:
  - the Sisyphus orchestrator delegates by *category* (visual-engineering, ultrabrain, deep, quick…), each category being routed to a model;
  - background agents run in parallel to keep the orchestrator's context light;
  - a Todo Enforcer nudges idle agents; hash-anchored edits (`LINE#ID`) avoid editing stale lines;
  - three editions: OpenCode plugin, Light for Codex CLI, OmO Native (beta);
  - the README states "Anthropic blocked OpenCode because of us" (community statement).
- **Gas Town** (Steve Yegge; repo moved under the `gastownhall` organization) — [Gas Town README](https://github.com/steveyegge/gastown) `[community]`. Roles:
  - Mayor: coordinator;
  - Polecats: workers with persistent identity and ephemeral sessions;
  - Witness, Deacon, Dogs: monitoring and nudging of stuck agents;
  - Refinery: "Bors-style" merge queue using bisection; polecats never push to main;
  - Overseer: escalations; Crew: the human.

  `scheduler.max_polecats` caps concurrency.
- **A2A** — [a2aproject/A2A](https://github.com/a2aproject/A2A), [CHANGELOG](https://github.com/a2aproject/A2A/blob/main/CHANGELOG.md) `[official docs]`:
  - Linux Foundation project (contributed by Google), Apache 2.0 license;
  - v1.0.0 on 2026-03-12, with breaking changes: separation of application protocol / transport bindings, `tasks/list`, modernized OAuth, gRPC multi-tenancy; v1.0.1 on 2026-05-26;
  - Agent Cards, JSON-RPC 2.0 over HTTP(S), gRPC, SSE streaming, push notifications;
  - agents "collaborate without needing to share internal memory, proprietary logic, or specific tool implementations"; A2A presents itself as a complement to MCP.

### Inferences
- Platforms converge: star by default, peers optional, bounded depth (1 to 3 levels), short text messages rather than history sharing, explicit trust boundary (agent reports and messages "carry no authority" and do not count as consent). Each therefore implements "isolate contexts, share artifacts".
- Worktrees and merge queues resolve *file* conflicts. They resolve neither conflicts of *implicit decisions* (Cognition) nor those of *expectations* (CooperBench): these require an explicit shared state and an arbiter.
- A2A serves organizational boundaries (agency ↔ client ↔ vendor) through its opacity. It is not a context-sharing mechanism within a project.

### Gaps
- Official Codex docs not read directly: exact semantics of `max_depth` / `max_threads` and the GA date of subagents to be confirmed.
- No independent benchmark compares these primitives. The roadmap for agent teams (leaving experimental status) is unknown.
- Effectiveness of Gas Town, OmO and Beads: no evaluation, only README claims.

## Q4. What knowledge from organizational science is transferable (TMS, Team Topologies, Brooks, Conway)? Is there work applying it to LLM agents?

### Takeaway
The analogies are strong and partly supported. Team Topologies' cognitive load maps to the context budget (context rot); Brooks' law, to the measured coordination costs; Conway's law, to agent topologies that copy the org chart. Formal application remains embryonic: a few 2026 preprints on transactive memory (MATM, LLMA-Mem) and G-Memory, based on organizational memory theory. Team Topologies, Brooks and Conway are covered only in practitioner blogs.

### Cited Findings
- Foundation: transactive memory (TMS) is a group system that combines individual memories and a shared "who knows what" directory — [Wegner, "Transactive Memory: A Contemporary Analysis of the Group Mind", in *Theories of Group Behavior*, Springer, 1987](https://doi.org/10.1007/978-1-4612-4634-3_9) `[peer-reviewed]` (foundational, not re-consulted).
- MATM: "producer" agents deposit their trajectories into a shared repository, from which "consumer" agents draw. Result: better downstream performance and fewer interaction steps, without coordination or joint training — [Multi-Agent Transactive Memory, arXiv 2606.19911, June 2026](https://arxiv.org/abs/2606.19911) (via excerpt) `[preprint]`.
- LLMA-Mem combines episodic, procedural and transactive memory; transactive memory models the agents' capabilities and coordination patterns. Title: "Scaling Teams or Scaling Time?" — [arXiv 2604.03295, Apr. 2026](https://arxiv.org/abs/2604.03295) (via excerpt) `[preprint]`.
- Native "who knows what" directories: A2A Agent Cards (cf. Q3), the `members` array of the team config readable by teammates, a subagent's list of sibling agents — [Agent teams](https://code.claude.com/docs/en/agent-teams), [Subagents](https://code.claude.com/docs/en/sub-agents) `[official docs]`. To these is added `gt seance` in Gas Town (cf. Q3).
- Team Topologies defines 4 team types (stream-aligned, enabling, complicated-subsystem, platform) and 3 interaction modes (collaboration, X-as-a-Service, facilitating); cognitive load is a design constraint there — [teamtopologies.com (Skelton & Pais, 2019)](https://teamtopologies.com/) `[community]`.
- Skelton presents TT as an "infrastructure for agency" for human, hybrid or agentic AI teams with "bounded agency" — [Matthew Skelton](https://matthewskelton.com/blog/team-topologies-as-the-infrastructure-for-agency) (via excerpt) `[community]`.
- Several practitioners equate cognitive load with the context window and apply the interaction modes to agent orchestration, including Claude agent teams. These analogies are asserted, not measured — [Hands-on Architects, 2026](https://handsonarchitects.com/blog/2026/team-topologies-ai-harness-cognitive-load/), [O. Wulveryck, 2026-06-24](https://blog.owulveryck.info/2026/06/24/who-does-what-team-topologies-for-the-agentic-platform.html), [E. Irwin, Medium](https://medium.com/@eric.irwin/borrowing-from-team-topologies-to-make-sense-of-claagent-teams-dd2fea7a0d23) (via excerpts) `[community]`.
- Empirical support for the cognitive load ↔ context analogy: performance degrades as context grows (context rot), and attention is a limited budget — [Anthropic, 2025-09-29](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) `[vendor blog]`.
- Brooks (coordination cost), quantitative indicators (cf. Q1):
  - 20 agents → throughput of 2–3 (Cursor);
  - −30% in peer-to-peer (CooperBench);
  - −39 to −70% on sequential tasks (Kim et al.);
  - unpartitionable task = zero parallelism (Carlini);
  - Claude Code doc: "Token costs scale linearly", "Coordination overhead increases", "Diminishing returns" — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]`.
- Practitioner debate on Brooks (via excerpts) `[community]`:
  - thesis: "we are not escaping Brooks' Law with agents" — [M. Demirbas, 2026-01](http://muratbuffalo.blogspot.com/2026/01/agentic-ai-and-mythical-agent-month.html); [W. McKinney, "The Mythical Agent-Month"](https://wesmckinney.com/blog/mythical-agent-month/);
  - counter-thesis: conceptual integrity comes from a single mind, and an agent-assisted builder preserves it at lower cost — [G. Juvin, 2026-05](https://medium.com/@gtnjuvin/how-agentic-builders-bend-brookss-law-5468d994e693).
- Conway: multi-agent topologies copy the organization by default, silos and bottlenecks included. The post claims, without a source, that peer-to-peer group-chat topologies "failed to survive 2026 production deployments" — [Conway's Law Comes for Your Agent Fleet, TianPan, 2026-06-30](https://tianpan.co/blog/2026/06/30/conways-law-comes-for-your-agent-fleet) (via excerpt) `[community]`. Original law — [Conway, "How Do Committees Invent?", *Datamation*, 1968](http://www.melconway.com/Home/Committees_Paper.html) `[peer-reviewed]` (foundational).

### Inferences
- TMS → agents: the directory (roster, Agent Card), specialization (role subagents) and coordination (task graph + claims) already exist. *Credibility* (trusting others' expertise) corresponds to verification, a measured weak point (TeamBench). Since agents have no memory between sessions, the TMS must be externalized in artifacts.
- TT interaction modes → primitives, a testable design grid:
  - X-as-a-Service ≈ subagent under contract (input = task, output = summary);
  - collaboration ≈ agent teams (costly, to be time-limited);
  - facilitating ≈ advisor / Smart Friend / reviewer.
- Brooks describes a "Surgical Team": a single surgeon writes, the team assists. This is Cognition 2026's single writer + agents contributing intelligence. Anthropic's rule, "divide work by what context it requires, not by what kind of work it is", resembles an inverse Conway maneuver, which goes against pipelines modeled on the agency org chart (PM → Architect → Dev → QA).

### Gaps
- No peer-reviewed study applies Team Topologies or Conway to LLM agents. TMS appears only in 2026 preprints; human–agent TMS in software engineering was not examined.
- Not read (titles only): [High Volatility and Action Bias Distinguish LLMs from Humans in Group Coordination, arXiv 2604.02578](https://arxiv.org/abs/2604.02578); [2026 Frontiers article on AI and Team Topologies](https://www.frontiersin.org/journals/behavioral-neuroscience/articles/10.3389/fnbeh.2026.1820247/full).

## Q5. What role for the human (validation, arbitration, checkpoints), and what failure modes are known?

### Takeaway
The dominant failures are semantic, not technical. Worktrees and merge queues resolve file conflicts. What remains: vague specs, wrong expectations about what the others are doing, unmet commitments, complacent verification (an LLM verifier approves 49% of failing submissions) and drift. The human is most effective at a few rare, high-value points: initial co-planning, arbitration of implicit decisions, validation backed by executable criteria. Native primitives do not impose these checkpoints by default: in Claude Code, the lead automatically approves a teammate's plan.

### Cited Findings

**Role of the human**
- Magentic-UI — [Magentic-UI, Mozannar et al., Microsoft Research, 2025-05-19](https://www.microsoft.com/en-us/research/blog/magentic-ui-an-experimental-human-centered-web-agent/) `[vendor blog]`:
  - mechanisms: co-planning (editable plan before execution), co-tasking (pause, take over), action guards (approval of irreversible actions), plan reuse (~3× faster);
  - GAIA: 30.3% autonomous; 51.9% with a simulated user who has information (+71%); 42.6% when the simulated user is a stronger model;
  - help is requested in only 10% of tasks (1.1 requests on average);
  - caveat: these are simulated users, not humans.
- Claude Code agent teams — [Agent teams docs](https://code.claude.com/docs/en/agent-teams) `[official docs]`:
  - "Claude Code approves the plan in the lead's session as soon as the request arrives, without the lead reviewing it";
  - teammates' permission requests bubble up into the lead's session;
  - "Letting a team run unattended for too long increases the risk of wasted effort";
  - the lead may conclude too early, or implement itself instead of waiting for its teammates;
  - hooks serve as quality gates.
- Trust between agents: an agent message is not the user's consent; a relayed approval is treated as untrusted; a refusal cannot be circumvented by going through another agent — [Agent teams](https://code.claude.com/docs/en/agent-teams), [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging) `[official docs]`.
- Gas Town: the human is Crew in the organization; `--notify` convoys as approval gates, escalations up to the Overseer, nudge/handoff commands — [README](https://github.com/steveyegge/gastown) `[community]`.
- Human testing catches what automated evaluations miss: hallucinations, system failures, bias toward SEO farms — [Anthropic, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system) `[vendor blog]`. At Cognition, an agent-vs-agent review comes before the human opens the PR (Devin Review, cf. Q1).

**Failure modes (mechanism → sourced example)**
- *Drift / tunnel vision*: periodic fresh restarts + judge; the model choice matters — [Cursor](https://cursor.com/blog/scaling-agents) (via excerpt).
- *Premature victory / one-shotting* — [Anthropic harness](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). Verifier agents also have their "early victory problem" without an explicit requirement ("You MUST run the complete test suite") — [Claude blog 2026-01-23](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them).
- *Duplicated work*: vague task descriptions send several subagents onto the same topic, and 50 subagents are launched for a simple query — [Anthropic 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system); all agents stumble on the same bug — [Carlini](https://www.anthropic.com/engineering/building-c-compiler).
- *Edit conflicts*: "Two teammates editing the same file leads to overwrites" — [Agent teams docs](https://code.claude.com/docs/en/agent-teams). Frequent merge conflicts (Carlini); bisecting merge queue (Gas Town); hash-anchored edits (OmO).
- *Loss of intent / implicit decisions*: Flappy Bird (Cognition 2025); Inter-Agent Misalignment = 36.94% of MAST failures (cf. Q1); "telephone game" of handoffs between roles (Anthropic 2026).
- *Misalignment between roles*:
  - the Verifier tries to edit the Executor's code (3.6× more often without an OS barrier) and approves 49% of failing submissions — [TeamBench](https://arxiv.org/abs/2605.07073) (via excerpt);
  - CooperBench classifies failures into *expectation* 42% (the partner's state is not incorporated), *commitment* 32% (unfulfilled promises, unverifiable claims) and *communication* 26% (unanswered questions) — [CooperBench README](https://github.com/cooperbench/CooperBench).
- *Contention and risk aversion*: locks held too long, then agents avoiding hard tasks under optimistic concurrency — [Cursor](https://cursor.com/blog/scaling-agents) (via excerpt).
- *Error amplification*: 17.2× without a coordinator vs 4.4× with — [Kim et al.](https://arxiv.org/abs/2512.08296) (via excerpt).
- *Context pollution*: verbose test outputs saturate the context; fix: logs in files — [Carlini](https://www.anthropic.com/engineering/building-c-compiler).
- *Stale coordination state*: "Task status can lag" — [Agent teams docs](https://code.claude.com/docs/en/agent-teams).

### Inferences
- Placing the human at artifact boundaries (spec, plan, merge) and relying on deterministic gates (tests, JSON feature list, `TaskCompleted` hooks) is better than keeping the human in the chat loop. Magentic-UI suggests that a rare, targeted call (10% of tasks) brings a lot.
- An LLM verifier does not replace QA: executable graders are needed. The human arbitrates the implicit decisions (style, UX, architecture) that automatic verification does not see: this is the role of the PM or the lead in an agency.
- Failure modes fall into two families:
  - *write coordination* (conflicts, duplication): handled by tooling;
  - *semantic alignment* (intent, expectations, verification): unresolved; the human and structured artifacts are decisive here.

### Gaps
- No quantitative study found on the optimal frequency and placement of human checkpoints in software engineering MAS. Details of TeamBench's human study (40 sessions) not consulted.
- Relevant titles not read: [Cheap Code, Costly Judgment: A Case Study on Governable Agentic Software Engineering, arXiv 2607.01087](https://arxiv.org/abs/2607.01087); [Coordination as an Architectural Layer for LLM-Based Multi-Agent Systems, arXiv 2605.03310](https://arxiv.org/abs/2605.03310); [Improving the Efficiency of Language Agent Teams with Adaptive Task Graphs, arXiv 2605.06320](https://arxiv.org/abs/2605.06320).

## Implications for the POC / open questions
- **H1, work split.** Hypothesis: "split by context + one writer per module + fresh-context verifier" beats "role pipeline PM→Architect→Dev→QA with handoffs", on success and on tokens.
  - Baseline: a single agent + progress file.
  - Metrics: success on executable criteria; tokens (multiplier vs single agent); merge conflicts; duplicated work; verifier false-approval rate; human time; CooperBench/MAST failure categories (expectation, commitment, communication, specification).
- **H2, shared state.** Hypothesis: an external "project state", served as role projections, reduces expectation errors compared with free-form messaging, at equal or lower token cost. It would contain a task graph with dependencies and claims, a decision log/ADR and a progress JSON derived from tests. No evidence exists: this is a possible contribution of the paper.
- **H3, checkpoints.** Hypothesis: three human checkpoints are enough (spec co-planning, plan validation, merge). In Claude Code: disable automatic plan approval, wire `TaskCompleted` hooks to the tests, limit to 3–5 agents.
- **Implementation choices**:
  - worktrees + merge queue for dev agents;
  - JSON for the state;
  - handoff summaries ≤ ~2k tokens, with references;
  - read-only review lenses (security, UX, perf);
  - token budget per client project: the 3–15× multiplier must be justified by the value.
- **Contradictions to keep visible in the paper**:
  - sharing full traces (Cognition 2025) vs compact summaries (Anthropic, Claude Code), reconciled by the single writer (Cognition 2026);
  - role pipelines positive (MetaGPT 2023-24) vs negative or neutral (Anthropic 2026, TeamBench);
  - figures varying by version: CooperBench −30% vs ~−50%; MAST 1,000+ vs 1,642 traces;
  - publication status of Kim et al.;
  - default depth of Codex subagents.
- **Open questions**:
  - how to *measure* shared awareness: probe an agent about the others' state, count expectation errors?
  - what granularity should the role projections have?
  - how to make a "who knows what" directory persist from one session to the next?
  - how to protect client confidentiality when agents share a memory (Collaborative Memory-style access control, A2A opacity)?
  - do the results hold with stronger 2026 models? Kim et al. and TeamBench suggest the value of the team drops when the single agent is already good;
  - what stability should we expect from primitives that are still experimental (agent teams)?
