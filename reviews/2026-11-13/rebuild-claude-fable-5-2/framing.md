# Framing

Date: 2026-11-13. Stage: state of the art only; a proof of concept (POC) and a paper are planned after this run. Situation: one owner, working part-time.

## Goal

Find out how to work efficiently with AI agents on projects. Here a project is work toward one goal that spans many sessions, often with several people and roles, where information arrives over time and can contradict itself.

## Research questions

RQ1 (core): Continuity. How can an AI agent carry the state of a project (goal, decisions, progress, conventions) across many sessions, and what is the measured effect of each mechanism (memory systems, context files, compaction, external notes) on task success and cost?

RQ2 (core): Change and contradiction. When project information arrives over time and contradicts earlier information, how do agents and their memory behave, and which methods detect, resolve or expose the conflict?

RQ3 (core): People, roles and agents. How should work be divided and coordinated between several people, several roles and one or several agents, and what is the measured effect on results and on coordination failures?

RQ4 (core): Measured efficiency. What does working with AI agents measurably change in speed, quality and cost on real project work, and under which conditions is the effect positive, null or negative?

RQ5 (secondary): Autonomy and control. How long can agents work unattended, how do errors build up over long tasks, and which control practices (plans, specifications, tests, review, checkpoints) keep long work reliable?

RQ6 (secondary): Evaluation. Which benchmarks and metrics evaluate agents on long, multi-session, multi-actor work, and what are their known validity limits?

The first three questions map one-to-one to the three properties of a project in the brief (many sessions; information that changes and contradicts itself; several people and roles). The fourth fixes what "efficiently" means before any POC claims a gain. The last two support the others: how much unattended work is safe to plan for, and how the POC can be evaluated.

## Scope

In scope:

- Agents built on large language models (LLMs) that use tools over many steps, used by people for project work.
- Software projects as the main evidence base (most measured data is there), plus knowledge work in general where studies exist.
- Sources dated 2023-01-01 to 2026-11-13.
- Practices one part-time owner can apply with off-the-shelf models and tools.

Out of scope:

- Training or fine-tuning models, reinforcement learning, robotics.
- Single-turn prompt tips.
- Agent security (prompt injection, memory poisoning), ethics, law, labour-market effects, vendor price comparisons, except where a source bears directly on a question.
- Building the POC and writing the paper.

## Terms

- AI agent: an LLM that runs in a loop, calls tools and acts toward a goal with limited human input at each step.
- Session: one continuous run of an agent. A new session starts without the earlier conversation unless something carries it over.
- Context window: the text the model can read at one time. Context engineering: choosing what goes into it at each step.
- External memory: any store outside the model weights that persists across sessions (files, notes, vector or graph stores).
- Context file: a file loaded at the start of each session to brief the agent (for example AGENTS.md or CLAUDE.md).
- Compaction: replacing a long history with a summary to free the context window.
- Harness: the code and conventions around the model (tools, prompts, loops, checks).
- Role: a named responsibility held by a person or an agent (owner, planner, implementer, reviewer).
- Multi-agent system: several agent instances with separate contexts that work on one goal.
- Knowledge conflict: two pieces of information that cannot both be true at the same time (between sources, between dates, or between the context and what the model learned in training).
- Staleness: stored information that was true and no longer is. Knowledge update: replacing or invalidating a stored fact when a newer one arrives.
- Time horizon: the length of task, measured in human working time, that an agent completes with a given probability.
- Vendor claim: a result reported by the organisation that sells the product or model concerned and not independently replicated.
- Efficiency: accepted results per unit of human time and money, at equal or better quality.

## How answers will be measured

### In this run (state of the art)

- Every source gets a level: A peer-reviewed; B preprint, public benchmark or independent research; C official or vendor source; D community or press.
- Every finding in `sota/` carries its source key; the finding that introduces a source gives its absolute date and study design; numbers carry their unit.
- Status of an answer: supported (at least two independent A or B sources agree); contested (A or B sources disagree; both versions kept, dated); weak (only C or D sources); open (no source found).
- Vendor claims are flagged in the text and never count toward "supported".

### In the POC

| Topic | Question and marker | What counts as an answer in this run | Metric for the POC |
|---|---|---|---|
| Continuity | RQ1, core | Mechanisms ranked by measured effect on cross-session tasks | Success rate on tasks that depend on earlier sessions (%); facts the human must restate per session (count); resume time (minutes); tokens and cost per session |
| Change and contradiction | RQ2, core | Measured behaviour under updates and conflicts; methods with measured gains | Stale-answer rate (%); precision and recall of conflict detection on seeded contradictions; share of conflicts shown to a human (%); sessions until a new fact is used |
| People, roles and agents | RQ3, core | Division-of-work patterns with measured outcomes; catalogue of coordination failures | Human attention minutes per accepted deliverable; rework rate (%); coordination failures per task; facts lost per hand-off |
| Measured efficiency | RQ4, core | Effect sizes with design, population, date and tool generation | Measured wall-clock time per task; acceptance or defect rate; cost per accepted task; gap between self-estimated and measured speed-up |
| Autonomy and control | RQ5, secondary | Measured limits of unattended work; control practices with evidence level | Longest unattended run with an accepted result (minutes); success on all of k repeated runs; human interventions per hour; share of outputs that pass tests but fail review |
| Evaluation | RQ6, secondary | Benchmarks and metrics mapped to project properties, with validity limits | Coverage checklist: multi-session, knowledge updates, several actors, cost reported, validity audit |

A hypothesis is testable when it names an intervention, a comparison condition, a metric with a unit and an expected direction, and when one part-time owner can check it with off-the-shelf tools.
