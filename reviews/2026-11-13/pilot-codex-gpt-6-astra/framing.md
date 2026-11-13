# Framing

Review cutoff and research date: 2026-11-13.

RQ1 (core): Which ways of organizing human–AI agent work reduce a part-time owner's total effort to achieve an accepted project outcome across multiple sessions, while preserving valid context when information changes or conflicts and work passes between roles?

## Scope

The unit of interest is one project with one accountable owner, interrupted sessions, evolving evidence, and potentially several human or agent contributors. Include research, writing, planning, and software work. Treat coding studies as evidence about their own settings, with transfer to other project types explicitly qualified.

Compare ordinary chat/history reuse with selective persistent project records, retrieval or structured memory, explicit handoffs, and additional agents or reviewers. Include setup, maintenance, coordination, verification, and recovery costs. These are dimensions of the single question, not additional research questions.

This run produces a state-of-the-art review and hypotheses only. It excludes implementation, product procurement, a POC, new experiments, and a paper. It does not attempt a comprehensive model leaderboard or an enterprise deployment design.

## Working definitions

| Term | Definition for this review |
| --- | --- |
| Project | Work toward one outcome with explicit acceptance conditions, spanning multiple sessions. |
| Session | A bounded work episode; resumption may involve a different context window, agent, person, or elapsed-time interruption. |
| Agent | A model-based system that can select and execute steps using tools and feedback. Chat-assistance studies are adjacent evidence, not automatically agent studies. |
| Role | A responsibility, such as owner, researcher, executor, or reviewer; it need not be a separate concurrent agent. |
| Project state | Current goal, constraints, accepted decisions, evidence, artifacts, task dependencies, unresolved questions, and next actions. |
| Memory | Information retained across sessions; distinguish source records from derived summaries, retrieved context, and approved decisions. |
| Handoff | Transfer of a bounded assignment, relevant state, artifacts, and completion evidence to another session or contributor. |
| Conflict | Incompatible claims about the same subject and applicable time; distinguish genuine disagreement from a change of state or a correction. |
| Accepted outcome | An artifact or state satisfying a rubric fixed before comparison, including still-valid earlier requirements. |
| Efficiency | Less total human effort for comparable accepted outcomes, subject to quality and cost constraints. |

## How the answer will be assessed

For this review, assess each finding by study design, directness to interrupted projects, outcome measured, limitations, and independence. A or B evidence is necessary for the core question; vendor guidance may suggest mechanisms but cannot establish owner productivity by itself. Source levels describe publication type, not certainty. Separate observations, author explanations, and this review's proposals.

For a later evaluation, use the following operational measures. These are proposed definitions, not results from this run.

| Measure | Operational definition |
| --- | --- |
| Primary: owner effort per accepted work package | All owner minutes spent on setup, briefing, record maintenance, monitoring, review, correction, and restart, divided by accepted packages of comparable scope. Include effort spent on failures. If none are accepted, report failure and total effort rather than a finite efficiency score. |
| Quality and completion | Fraction of assigned packages accepted; fraction of applicable rubric items satisfied; number of serious defects and inherited-requirement violations. An apparently faster workflow fails the comparison if it lowers acceptance or introduces serious defects. |
| Resumption | Owner minutes from reopening a project to the first correctly scoped action; separately count repeated questions and duplicated work. |
| State correctness | Proportion of predefined probes answered or acted on correctly: current decision, historical decision, changed fact, unresolved conflict, missing evidence, and role ownership. |
| Coordination | Human minutes spent assigning and reconciling work; duplicate effort, incompatible edits, and missed dependencies per package. |
| Cost and latency | Total model/tool cost, including ingestion, retrieval, summaries, retries, and reviewers; elapsed completion time reported separately from human attention. |
| Reliability | Per-run acceptance and the fraction of repeated scenarios accepted on every run; do not infer repeated-run reliability from one successful demonstration. |

Later comparisons should hold task scope, acceptance rubric, model/version, tools, and budget constant where possible. Compare the owner's existing workflow, a single agent with ordinary history, and one added mechanism at a time. Use matched packages and counterbalance ordering; avoid repeating the same task for the owner without accounting for learning. Log failures, abandoned attempts, and selection effects. A single-owner pilot can establish local usefulness, not population-wide effectiveness. The numerical thresholds in the hypotheses are proposed practical targets to predeclare before a later test, not literature-derived effect sizes.

## Review method

Use a bounded, purposive search of primary research and official technical accounts available by 2026-11-13. Search broadly, then follow relevant papers and updated versions; look specifically for adverse results and evidence beyond coding. Record every discovery query and targeted text search in `search-log.md`. Keep a source only when its primary text supports a relevant finding or a necessary qualification. No meta-analysis is attempted because the outcomes and settings differ. `sources.md` records the exact versions and sections read; `decisions.md` records review choices and limitations.
