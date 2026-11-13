# Framing: efficient work with AI agents across a project

Research cutoff and access date: 2026-11-13. This is a critical scoping review for one owner working part-time. It ends at the state of the art; it does not implement a proof of concept, run an experiment, or draft a paper. The owner has not specified a domain, weekly hours, budget, or existing tools. Recommendations are therefore conditional, and numerical targets in the hypotheses are proposed decision thresholds, not promised improvements.

## Research questions

- RQ1 (core): How can agents preserve and update trustworthy project state across sessions, people, and roles when new information can contradict earlier information?
- RQ2 (core): Which divisions of work, roles, handoffs, controls, and human-agent interaction patterns make multi-session projects efficient, and when are multiple agents justified?
- RQ3 (core): How should net efficiency, quality, and reliability of agent-assisted projects be assessed across sessions, and what does existing evidence actually establish?
- RQ4 (secondary): Which capabilities should a part-time owner adopt, reuse, or defer, given their maintenance burden and the strength of the evidence?

RQ1 concerns the state carried forward; RQ2 concerns who may act on it and how work is coordinated; RQ3 concerns whether the result is better after counting all work; RQ4 translates the answers into bounded adoption choices. Every question has its own synthesis in `sota/RQn.md`. The cross-cutting answer and hypotheses are in `sota/README.md`.

## Scope and units of analysis

The target is knowledge work toward an evolving goal: research, analysis, writing, planning, and software work. A qualifying project crosses at least two working sessions and involves persistent artifacts or decisions. Multiple human contributors and specialized agents are possible, not mandatory. A single owner can hold several roles at different times.

Include evidence about context and memory, temporal updates, source attribution, contradictory requirements, ownership and permission, delegation, handoffs, asynchronous review, execution recovery, verification, resource costs, and real human outcomes. Include bounded task and memory benchmarks as mechanism evidence, while explicitly distinguishing them from multi-session project evidence. Software studies are a useful subset, not a definition of all projects.

Exclude robotics as a primary application, model training as the main intervention, a general model leaderboard, vendor feature shopping, and autonomous-company narratives without inspectable methods. Relevant security belongs in scope where it affects project state, permissions, recovery, or the cost of supervision. Regulatory advice and a general security audit do not.

The main unit of judgment is a **project episode**: work on an accepted goal through a sequence of sessions, including changes, interruptions, review, and recovery. Subunits are a work item, an artifact revision, a decision, an agent run, and a human intervention. Report both per-item and whole-project results; do not infer the latter solely from the former.

## Operational terms

These definitions fix this dossier's vocabulary rather than asserting universal terminology.

| Term | Definition used here |
| --- | --- |
| Project | Work toward one goal over several sessions, with persistent evidence, decisions, and outputs. |
| Agent | A model-based system that selects steps and may call tools to progress toward a delegated objective. |
| Session / run | A session is one period of working interaction; a run is one execution of the agent workflow. A project can outlive both. |
| Role / owner | A role specifies responsibility; its owner is the accountable person or system. Role labels alone do not confer authority. |
| Project state | The current goal, acceptance criteria, constraints, evidence, decisions, artifact versions, work status, and unresolved questions. |
| Context / memory | Context is what the model receives for an invocation; memory is stored information available across invocations. Neither is automatically authoritative. |
| Provenance | A trace from a claim or artifact to its source, author or actor, version, and relevant times. |
| Contradiction | Two assertions that cannot both apply under the same scope and effective time. A changed decision, correction, uncertain assertion, and malicious instruction require different treatment. |
| Valid time / recorded time | When an assertion applies in the project versus when it entered the system. Late-arriving information can have an earlier valid time. |
| Handoff | A transfer of responsibility with a goal, bounded inputs, artifact references, acceptance criteria, permissions, and unresolved issues. |
| Harness / runtime | The surrounding software and operational rules that provide tools, state, execution, control, and evidence for the agent. |
| Efficiency | Accepted project progress relative to human effort, elapsed time, money, and quality constraints; no single proxy is sufficient. |
| Verification | Checking outputs and permitted actions against independent evidence or explicit criteria, with uncertainty retained when checks are insufficient. |

## How answers will be measured

The present review measures **evidence coverage and applicability**, not an intervention effect. For each core question: at least ten distinct read sources, at least one A or B source, explicit findings, limitations, dated disagreements, and a proposed measurable comparison. A source cited twice or a paper plus its duplicate landing page counts once. Source count is a coverage rule, not a confidence score.

| Question | Evidence to extract now | Measurements for a later evaluation |
| --- | --- | --- |
| RQ1 | Memory mechanism, update semantics, provenance, authority, evaluation tasks, failure cases, and scope of longitudinal evidence. | Correct current-state answers; stale assertions used in actions; unresolved conflicts exposed; time to resume after interruption; traceable accepted claims; revoked facts or permissions reused. |
| RQ2 | Task dependency, team topology, role boundaries, human participation, communication cost, review quality, and failure taxonomy. | Accepted work items per owner-hour; handoff defects; duplicated or conflicting work; review/correction minutes; escalation frequency; elapsed time and cost at matched quality. |
| RQ3 | Study design, comparator, population, horizon, model/harness version, uncertainty, quality definition, and total cost. | Net owner time, total human effort, accepted milestones, elapsed lead time, serious defects, repeated-run success, recovery effort, and monetary cost. |
| RQ4 | Capability maturity versus empirical benefit, dependencies, exportability, maintenance obligations, and unresolved costs. | Setup and maintenance hours; recovery and migration effort; recurring spend; owner interruptions; break-even volume; retained quality and provenance after a change of tool. |

For a later comparison, log owner time in non-overlapping categories: briefing, active production, context recovery, review, correction, coordination, and operation/maintenance. Report other contributors' time separately and also as total human effort. Log unattended agent duration separately from human effort; elapsed lead time includes waiting. Define **net owner time saved** as comparator owner-hours minus intervention owner-hours, including amortized setup and maintenance over a declared observation horizon. Report money separately unless an explicitly chosen hourly value is used.

Define an accepted milestone before scoring, with dated changes to acceptance criteria preserved. Count rejected work, failed runs, abandoned tasks, and later rework in the denominator. Do not equate tokens, commits, drafts, satisfaction, or a passed benchmark item with accepted project progress. Record the proportion of all eligible tasks actually assigned to the agent to expose selection effects.

A later feasible study could use matched work items within the owner's project, counterbalanced ordering, and repeated interruption/change scenarios. Hold model, tools, available evidence, budget, and quality rubric constant when isolating a harness or coordination change. Score artifacts blind to condition where feasible; use objective checks and a human rubric for matters without an executable oracle. Report medians, distributions, effect uncertainty, and failure counts; do not present a small owner-specific pilot as a population estimate. This is a proposed evaluation design, not work performed in this run.

## Search and evidence protocol

Search the public web and primary literature, using broad discovery followed by targeted searches for mechanisms, contrary findings, recent updates, and original sources. Search recent work through 2026-11-13 as well as older foundations. English-accessible, substantive primary sources receive preference. This is a scoped, purposive review, not an exhaustive systematic review with a complete database export or preregistered screening protocol.

`search-log.md` records every web search query issued for this review, its date, candidate sources, and retention or rejection reasons. Opening a known URL or following a reference is recorded in reading notes rather than presented as a new query. Search-result summaries and third-party descriptions are discovery aids only. A retained source is marked `read: yes` only after opening substantive source text; `research/*-notes.md` and the source ledgers state which sections were read and any access limitations. Reading does not imply replicating code or experiments.

Use the brief's levels: A peer-reviewed; B preprint, public benchmark, or independent research; C official or vendor source; D community or press. Level describes provenance and publication status, not causal strength. A survey is not a controlled experiment. A vendor-authored preprint can be B while its results still require a vendor-claim flag. Note conflicts of interest and whether the evidence is direct, partial, or indirect for this project setting.

Use a verified publication/revision date in YYYY-MM-DD. When a page is undated, record 2026-11-13 explicitly as the access date, not its publication date. Cite the version actually read; later observations do not silently replace earlier results. Keep both sides of disagreements and explain differences in task, population, model, treatment, comparator, or measurement when the sources permit it. Distinguish observed results, author claims, this review's inferences, and proposed practices.

## Completion criteria

The review is complete when the six requested deliverable types exist, every research question has a synthesis, every factual claim in `sota/` has a source citation with `read: yes`, core coverage meets the brief, vendor claims and dated tensions are visible, and the cross-cutting synthesis ends with individually cited, falsifiable hypotheses H1, H2, and so on. Structural checks and a manual claim audit will be recorded in `decisions.md`. No proof of concept or empirical validation is claimed.
