# Framing

Date: 2026-11-12. Owner: one person, part-time. This run stops at the state of the art; the POC and the paper come later.

## Research questions

RQ1 (core): Which working practices and mechanisms make work with AI agents efficient on a project (many sessions, several people and roles, information that arrives over time and can contradict itself), and what measured evidence supports each of them as of 2026-11-12?

The question is answered along four facets. They are parts of the same question, not separate questions.

- Facet A, continuity: how project state survives from one session to the next (context limits, compaction, memory, handoff files).
- Facet B, change: how information that arrives later, replaces earlier information, or contradicts it is detected and resolved.
- Facet C, people and roles: how work and authority are split between several people, roles and agents, including review.
- Facet D, efficiency: what "efficient" means, how it has been measured, and what the practices of facets A to C cost.

## Scope

In scope:

- Agents built on large language models that plan and act through tools over many steps: mainly coding agents (most of the evidence), plus knowledge-work agents when the study covers teams, memory or contradictions.
- Projects, not single tasks: the unit of analysis is work that continues across sessions.
- Teams from one person to a few people, with agents. Priority goes to practices one part-time owner can run and maintain.
- Sources published between 2024-03-13 and 2026-11-12, in English, weighted toward 2025-01-01 and later because results change with each model generation.
- Evidence of all four levels (A to D), with the level always shown.

Out of scope:

- Model training, fine-tuning and model-internal memory.
- Security of agents and of their memory (prompt injection, memory poisoning, access control as a security topic).
- Vendor and price comparisons, tool tutorials.
- Effects on employment, skills and education.
- Building the POC or writing the paper.

## Terms

- Agent: a system in which a language model chooses and executes tool actions over several steps toward a goal.
- Session: one continuous run of an agent in one context window, from start to reset, compaction into a fresh window, or stop.
- Project: work toward one goal that spans many sessions, often with several people and roles.
- Harness: everything around the model that shapes a run: prompts, tools, loops, files, hooks, checks.
- Context: the tokens the model sees at one inference step. Context engineering is the choice of what goes in.
- Memory: any state kept outside the context window and loaded again later (files, notes, logs, databases, graphs).
- Context file: an instruction file loaded at the start of every session (for example AGENTS.md or CLAUDE.md).
- Compaction: replacing a long history by a summary so that work continues in a fresh window.
- Handoff: passing state from one session, agent or person to the next.
- Specification, plan, progress log, decision log: written project artifacts that state what is wanted, how it will be done, what was done, and what was decided and why.
- Supersession: a later statement replaces an earlier one. Contradiction: two statements that cannot both hold and whose order or authority does not settle the matter by itself.
- Principal: a person whose instructions carry authority for the agent. Role: a distinct responsibility of a person (owner, contributor, reviewer) or of an agent (planner, worker, evaluator).
- Verification: any check that work meets its requirements (tests, acceptance checks, review by a person or by another agent).
- Efficiency: accepted outcome per unit of human time, calendar time and money, at constant quality. Human time includes prompting, waiting, review and rework.
- Vendor claim: a statement by an organisation about its own product, model or internal use, not checked by an independent party.

## How answers will be measured

For this state of the art, an answer is a set of dated findings. Each finding is graded on three points.

1. Support: the sources read that back it, with their level (A peer-reviewed; B preprint, public benchmark, independent research; C official or vendor source; D community, press).
2. Kind of evidence: controlled experiment, benchmark, field data, case study, vendor report, or opinion.
3. Confidence: high when at least two independent sources of level A or B report converging measurements; medium when one source of level A or B reports a measurement, or when indirect A or B evidence agrees with vendor reports; low when only level C or D sources or a single case support it.

The state of the art is complete when each facet rests on at least three sources read, at least one of them of level A or B; when every contradiction between sources is listed with both versions and their dates; and when the gaps are listed.

For the later POC, the hypotheses in `sota/README.md` will be tested with these measures, taken per session and per project:

- Accepted work: share of requirements or milestones that pass their acceptance checks.
- Owner time: minutes of the owner's attention per accepted unit of work, split into briefing, review and rework.
- Calendar time and cost: elapsed days, tokens and money per accepted unit of work.
- Requirement retention: share of still-active requirements satisfied after N sessions, and number of regressions.
- Stale-information errors: number of agent actions based on a superseded or contradicted statement.
- Handoff fidelity: share of sessions that resume correctly without re-explanation, and minutes needed to resume.
- Rework: share of agent output modified or discarded by the owner.
- Perception gap: difference between the owner's estimated time saving and the measured one.
