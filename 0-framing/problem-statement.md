# Problem statement

Version 1.3 — 2026-10-02: second owner review (RQ7, H4); H1, H3, H5 approved. v1.2 — 2026-10-02: first owner review (RQ7, H4, H5, H8). v1.1 — 2026-09-24: v1 revised after the [state of the art](../1-state-of-the-art/README.md), then adjusted after source verification (H3, H5, H7).

## Context

Client projects with several roles (project manager, UX design, UI design, dev, QA…). Information arrives over the course of meetings and exchanges; client documentation is abundant, heterogeneous, sometimes contradictory. AI agents are effective on isolated tasks; the challenge is their effectiveness at project scale.

## Research questions

| RQ | Axis | Question |
|---|---|---|
| RQ1 | Coordination | How do parallel or dependent roles (agents and humans) stay informed of the work of others without degrading their own context? |
| RQ2 | Evolving context | How to turn a stream of heterogeneous, sometimes contradictory information into reliable, dated, traceable knowledge? |
| RQ3 | Agnosticism | What base stays portable across Claude Code, Codex, OpenCode and the direct API? |
| RQ4 | Economics | Which levers reduce tokens, cost and time at equal quality? |
| RQ5 | Model adaptation | How to calibrate the harness and reasoning effort depending on the model and the task? |
| RQ6 | Durability | How to design a system that stays useful — or fades away — as models improve? |
| RQ7 | Evaluation | How to measure the quality of the system built around a model (harness, instructions, skills, tools, workflow), separately from the model? |
| RQ8 | Base and specialization | What common base, and what setup per project type? |
| RQ9 | Security and confidentiality | What constraints do client data and projects impose? |

## Hypotheses

To be tested by the POC. In parentheses: what changed relative to version 0, then in v1.1 to v1.3.

- **H1 (RQ1)** — Project roles coordinate through an external project state (state, log, directory, assertions) served as role views; agents, for their part, are split by context, with one writer per zone and a fresh-context review. This yields fewer expectation errors and fewer tokens than a role pipeline or free-form messaging. *(v0 did not distinguish project roles from agent splitting.)*
- **H2 (RQ2)** — Dated, sourced and ranked assertions (validity date × authority), filtered before entering the context, with human arbitration of conflicts, produce fewer errors caused by contradictions and outdated information than access to raw documents, even with 1M tokens of context. *(Authority and prior filtering added.)*
- **H3 (RQ3)** — A base of standard files (`AGENTS.md`, spec-compliant skills, MCP) carries all the functionality; per-tool adapters are reduced to mechanical links and imports, with no logic or security rule of their own. *(v1.1: the `.claude/skills` link is necessary for Claude Code, not just ergonomic ([capture](../archive/2-poc/capture/README.md)).)*
- **H4 (RQ4, RQ5)** — At equal quality, cost per successful task drops mainly thanks to three levers: an architecture designed for the cache, an anti-overload audit of the instructions, low effort with a decision on verifiable failure. A lightweight decision model, calibrated on our data, is called only at fixed points: the start of a task (initial effort, skills to load), a failed check (retry at higher effort, or stop and report to the user), a question to the user, a permission request, integrating a source. It decides alone only when its confidence is extreme; otherwise it hands over to a larger model or a human. Each harness gets the points it supports natively, nothing more. *(Levers specified and ranked; v1.2: invocation points defined; v1.3: after a failure, the decision model chooses between a retry and the user.)*
- **H5 (RQ6)** — "Crutch" components (behavior instructions, imposed orchestration) lose their value within one or two model generations, all the faster when the task is easy for the model, and can become harmful; "environment" components (tools, tests, state, project knowledge) retain it. A component-by-component ablation, replayed with each new model on tasks of varying difficulty, is enough to keep the system up to date. The difficulty range comes from existing benchmarks with difficulty labels (Terminal-Bench, SWE-bench Verified), plus our scenario. *(Crutch / environment distinction; v1.1: role of task difficulty ([A6](../1-state-of-the-art/a6-durability.md)); v1.2: existing benchmark rather than tasks we build.)*
- **H6 (RQ8)** — Specialization by project type is a matter of knowledge (templates, glossaries, checklists, source hierarchy) and level of ceremony, rather than distinct workflows.
- **H7 (RQ9)** — Separating the agent that reads untrusted content from the one that acts, and isolating execution, costs little in efficiency on agency tasks, including when that content must trigger the action (ticket → code change). *(New; v1.1: this last case is not resolved in the literature ([A9](../1-state-of-the-art/a9-security.md)).)*

- **H8 (RQ8)** — For tasks with a mature external ecosystem (slides, video, documents), a pre-task step improves quality more than it costs: a decision model at the task-start hook (H4) picks skills from a curated library, or triggers a search for existing skills and frameworks, vetted before they enter the library. Third-party skills are untrusted content (H7). *(v1.2: added at the owner's request; curated, task-specific skills help on average, generic or self-written ones do not ([A8](../1-state-of-the-art/a8-base-and-specialization.md)).)*

RQ7 has no hypothesis: its answer is a method, the system's lift profile ([methodology](methodology.md#measuring-a-system-around-a-model)), which every experiment applies.

## Envisioned form

A three-layer model, from the most durable to the most perishable. The state of the art confirms this separation ([A6](../1-state-of-the-art/a6-durability.md)). The specification is in [model v0](../archive/2-poc/model-v0.md).

| Layer | Content | Lifespan |
|---|---|---|
| Project knowledge | Dated and sourced assertions, decisions, glossary, state, log | The project |
| Protocols | Integrate a source, arbitrate, start a session, hand over, review a deliverable | Several model generations |
| Adapters | Files specific to each tool, model and effort settings, specific skills | Until the next model; justified by a measurement |

A pack per project type is added to the first two layers, in the form of knowledge (H6).

## Scope

- **Included**: client projects; coding and document-production agents; mixed human-agent teams.
- **Excluded for now**: model training and fine-tuning; agents deployed in production at the client.
