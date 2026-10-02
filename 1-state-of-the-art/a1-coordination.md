# A1 — Multi-role coordination

> **RQ1** — How do parallel or dependent roles (agents and humans) stay informed of the work of others without degrading their own context?
>
> Reviewed: 2026-09-24 · Notes: [a1](notes/2026-09-23/a1-multi-role-coordination.md), [verification](notes/2026-09-24/check-a1-coordination.md)

## Findings

1. **Multi-agent pays off in parallelizable reading and costs in coupled writing.** It consumes 3 to 10 times more tokens than a single agent, according to Anthropic. It gains up to +81% on decomposable tasks (financial analysis), but loses 39 to 70% in sequential planning. Two peer agents, each coding a feature in the same repo, do 30% worse on average than a single agent handling both. [anthropic-2025-multiagent, anthropic-2026-multiagent, kim-2025-scaling, khatua-2026-cooperbench — A/B/C]
2. **Architecture that holds up in practice:** shallow hierarchy, isolated contexts, one writer per zone, separate verification. Cognition applies it in 2026 ("writes stay single-threaded"), as does Claude Managed Agents with its one-level delegation. Cursor comes close. [cursor-2026-scaling, cognition-2026-multiagents, claude-managed-agents — C]
3. **Split by context, not by role.** In an Anthropic experiment, planner, implementer, tester and reviewer agents spend more tokens coordinating than working. On TeamBench, a planner/executor/verifier team does not beat a single agent on average (+0.5 point, not significant), even with roles enforced by the OS; its verifier approves 49% of failing submissions. MetaGPT concluded the opposite with 2023 models. [anthropic-2026-multiagent, teambench-2026, hong-2024-metagpt — A/B/C]
4. **Isolate contexts, share artifacts.** A subagent returns a summary (often 1,000 to 2,000 tokens) and references. Durable state lives outside the context: task graph with dependencies and claims, progress file, feature list in JSON, git. Communicating more reduces merge conflicts without improving success. [anthropic-2025-context, anthropic-2025-harness, claudecode-agentteams, beads, khatua-2026-cooperbench — B/C/D]
5. **The dominant failures are semantic.** In CooperBench, 42% of failures come from wrong expectations about the other agent, 32% from unfulfilled commitments and 26% from communication. In MAST, 32% fall under inter-agent misalignment. Worktrees and merge queues resolve file conflicts, not implicit decisions. [khatua-2026-cooperbench, cemri-2025-mast, cognition-2025-dont — A/B/C]
6. **An informed human, consulted at the right moment, yields a lot.** On GAIA, a simulated user given a solution plan raises success from 30% to 52%: it is called on for help in only 10% of tasks and provides the final answer in 18%. No native primitive requires human review of plans: Claude Code approves a teammate's plan automatically; only its actions go through permission requests. [mozannar-2025-magenticui, claudecode-agentteams — B/C]
7. **Platforms converge, except on depth.** Everywhere, subagents with isolated context, capped in number, return a summary, not their history. Default depth: from 1 level (OpenCode, Claude Managed Agents) to 3 (Claude Code), with no fixed limit at OpenAI (Codex multi-agent V2, Responses API; status as of 2026-09-24). Claude Code declares agent reports non-authoritative; its agent teams remain experimental. A2A v1.0 (2026-03-12) targets exchanges between organizations, not a project's shared context. [claudecode-subagents, claudecode-agentteams, claude-managed-agents, codex-subagents, openai-responses-multiagent, opencode-agents, a2a-protocol — C]

## Approaches

| Approach | Principle | Evidence | Limitations |
|---|---|---|---|
| Single agent + external state | One context, progress in files | Baseline reference [anthropic-2025-harness] | Saturation on long tasks |
| Orchestrator → workers | Delegation, summaries returned | +90% on research, vendor figure [anthropic-2025-multiagent] | ~15× the tokens of a chat; poorly suited to coupled code |
| One writer + advisory agents | The other agents review, advise, do not write | Agent-on-agent review [cognition-2026-multiagents] | Vendor data |
| Planners / workers / judge | Independent workers, periodic restarts | Large autonomous projects, vendor figures [cursor-2026-scaling] | Hard-to-maintain code according to a third-party analysis (1.3/5) [sig-2026-fastrender] |
| Peers + shared state | Coordination through files and locks | 20 agents at the throughput of 2 or 3 [cursor-2026-scaling]; −30% [khatua-2026-cooperbench] | Contention, risk aversion |
| Role pipeline (SOP) | PM → architect → dev → QA | Positive in 2023 [hong-2024-metagpt]; neutral on average in 2026 [teambench-2026] | Handoff costs, information loss [teambench-2026] |
| Blackboard / pub-sub | Shared board, per-role subscriptions | Preprints [blackboard-2025] | No evaluation in software engineering |
| Transactive memory | "Who knows what" directory + shared repo | 2026 preprints [matm-2026, wu-2026-llmamem] | Embryonic |

## Tensions

- **Full traces or summaries?** Cognition (2025) shares full traces, Anthropic passes only summaries. Cognition (2026) reconciles them (finding 2) [cognition-2025-dont, anthropic-2025-multiagent, cognition-2026-multiagents].
- **Value of roles and model strength.** The team helps when the single agent struggles; when it exceeds about 45% success, it brings nothing or hurts [kim-2025-scaling, teambench-2026]. The benefit of roles declines as models improve ([A6](a6-durability.md)).

## Contributions from organizational science

Indirectly supported analogies, not tested on agents, except transactive memory (preprints).

| Concept | Transposition |
|---|---|
| Transactive memory [wegner-1987] | "Who knows what" directory externalized in files, since agents forget between sessions |
| Team Topologies [skelton-2019] | Cognitive load ≈ context budget. X-as-a-Service ≈ subagent under contract; collaboration ≈ agent teams (costly); facilitating ≈ advisory agent |
| Brooks's law [brooks-1975] | Measured coordination costs (finding 1); the "surgical team" ≈ an assisted writer |
| Conway's law [conway-1968] | A pipeline modeled on the PM → dev → QA org chart reproduces its silos |

## For the POC

- **Distinguish two levels.** Project roles (humans assisted by agents) share a state; agents are split by context. H1 is revised accordingly ([problem statement](../0-framing/problem-statement.md)).
- **To test:** an external project state served as role views, against free-form messaging. Possible contribution: only exploratory data exists (CooperBench, harness since corrected), where a shared state (56 to 62% success) beats messaging alone (26%) and a single agent (48%) [cooperbench-2026-team].
- **Statuses derived from verifiable signals** (tests, merge) rather than declared. Agents leave stale statuses and approve too easily.
- **Measures:** success on executable criteria, token multiplier versus a single agent, duplicates, conflicts, false approvals, human time, failures classified according to CooperBench and MAST.
- **Open questions:** how to measure shared awareness ([A7](a7-evaluation.md)), what granularity to give role views, where to place human checkpoints.
