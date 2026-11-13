# Framing

Date and evidence cutoff: 2026-11-13.

RQ1 (core): Which practices for persistent project state, changing or contradictory information, task delegation, and human oversight have evidence of improving the quality-adjusted efficiency of human–AI agent work across sessions, and what remains unvalidated for one part-time owner?

## Scope

Study projects with one continuing goal, several work sessions, evolving evidence or requirements, and potentially several human or agent roles. The operating constraint is one owner working part-time; additional collaborators are possible, not assumed. Cover empirical studies, public evaluations, and documented engineering practices available on or before 2026-11-13. Include coding, research, and knowledge-work evidence, while explicitly marking transfer between domains.

This run produces a state-of-the-art review. It does not build a proof of concept, run a project experiment, select a product, or draft the later paper. It is a targeted, auditable review rather than an exhaustive systematic review or a pooled meta-analysis.

## Working terms

- **Project:** work toward one goal that persists across sessions; its deliverables, constraints, evidence, and decisions can change.
- **Session:** one bounded period of human–agent work, ending at interruption, handoff, or context reset.
- **Agent:** a model-driven system able to choose steps and use tools toward a task; distinguish it from a fixed workflow and from a chat-only assistant.
- **Project state:** externally inspectable records of goal, current requirements, evidence, decisions, deliverables, progress, and unresolved issues.
- **Memory:** storage and retrieval of earlier information; distinguish raw evidence, derived summaries, currently accepted decisions, and reusable procedures.
- **Contradiction:** incompatible claims under the same entity, scope, and applicable time. A later fact is not automatically authoritative; distinguish a correction, a changed requirement, and an unresolved disagreement.
- **Handoff:** transfer of enough task context, authority, dependencies, and verification evidence for another session or role to continue.
- **Quality-adjusted efficiency:** accepted output at a specified quality threshold relative to total human effort and agent operating cost. Report human time, elapsed time, and money separately rather than hiding them in one score.

These are operational definitions chosen for this review, not claims of universal terminology.

## How the answer will be assessed

For every proposed practice, identify its mechanism, directly observed results, evidence level, limits, counterevidence, and relevance to the owner. Distinguish observations from the review's recommendations and hypotheses. Prefer original papers and official engineering reports; vendor results remain vendor claims even when technically detailed. Do not compare headline benchmark scores across different models, datasets, budgets, or graders.

The later evaluation should compare a minimal baseline (one agent, raw session history, ordinary task list) against explicit state and coordination practices on matched project episodes. Hold model, tools, task mix, and quality rubric fixed where practical; counterbalance order and disclose changes. No such experiment is performed here.

| Outcome | Operational measure for later testing |
| --- | --- |
| Owner effort | Active owner minutes spent briefing, checking, correcting, resolving conflicts, maintaining state, and restarting work; report components and total. |
| Useful output | Deliverables accepted against a predeclared rubric, with requirement coverage, evidence correctness, and regression checks. |
| Continuity | Minutes from a cold session start to the first verified useful action; successful resumption rate. |
| State correctness | Fraction of sampled current claims that are supported, correctly dated, and not superseded; unresolved conflicts surfaced before dependent action. |
| Change handling | Correct adoption of introduced requirement changes; stale decisions reused; silent overwrites; unnecessary repeated work. |
| Delegation | Accepted delegated outputs; owner review/integration minutes; dependency failures; duplicate work. |
| Cost and latency | Agent/tool spend per accepted output, wall-clock completion time, and retries; retain these separately from owner effort. |

For small samples, report per-episode results and uncertainty rather than claiming general significance. Thresholds in the final hypotheses are proposed decision criteria for a later study, not effects already established by the literature.
