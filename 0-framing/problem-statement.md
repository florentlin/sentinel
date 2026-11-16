# Problem statement

Updated: 2026-11-16 · Version: 2.1 ([decision 0008](../decisions/0008-reframing.md), [decision 0009](../decisions/0009-critique-triage.md))

## Context

AI agents run in harnesses such as Claude Code and Codex. A project spans many sessions, and what one session learns must reach the next ones, sometimes in another harness or with another model. Each harness has its own extension points ([A3](../1-state-of-the-art/a3-agnosticism.md) finding 5), and memory takes a different form in each tool ([A2](../1-state-of-the-art/a2-evolving-context.md) finding 9). Frontier models change monthly: five were released in September 2026 ([A5](../1-state-of-the-art/a5-model-adaptation.md) finding 6).

## Value

The results inform one decision: what an owner or a team should add to an agent harness beyond plain versioned files and a hand-written `AGENTS.md` (a memory store, a judge, coordination between roles), and when the addition pays back its set-up and upkeep, in accepted work per owner hour and per dollar ([decision rule](methodology.md#measurement)).

## Object of study

Overlays built on existing harnesses and portable across them, for projects. The harness and the model are chosen, not built. Terms are defined in the [glossary](glossary.md).

## Research questions

| RQ | Axis | Question | Rank |
|---|---|---|---|
| RQ1 | Memory | Which form of shared state gives more accepted work per owner hour and per dollar across sessions, harnesses and contributors: plain versioned files with a hand-written `AGENTS.md`, or structured state? From which project size or number of contributors does the structure pay off, and does it stay reliable when information changes or contradicts itself? | Core, 1 |
| RQ2 | Judge | At which points of a session does a judge improve results (routing, skills to load, retry or stop, permission requests), and when should it hand over to a larger model or a human? | Core, 2 |
| RQ3 | Portability | Which parts of an overlay work unchanged across harnesses, and which need an adapter per harness? | Core, 3 |
| RQ4 | Evaluation | How to measure what an overlay changes, separately from the harness and the model? The answer is the [measurement method](methodology.md#measurement), applied by every other question. | Core, method |
| RQ5 | Coordination | How do roles, human or agent, share project knowledge without overloading each other's context? | Secondary: the team level of RQ1 |
| RQ6 | Durability | How do an overlay's results change as models improve? | Secondary: RQ4 replayed on new models |
| RQ7 | External skills | When does a skill written by others improve results, and how is it kept safe and current? | Secondary |

Shared state is the project and user knowledge an overlay keeps between sessions. Structured state adds a schema, validity dates, and changes reviewed before they are merged. RQ1 covers what to store, at which level (user, team, project, folder), in which form, how it is loaded, and what happens to native memory.

## Scope

| | Content |
|---|---|
| Included | Overlays on existing harnesses, for projects; roles held by humans or agents. |
| Excluded | Building a harness; training or fine-tuning models; agents deployed in production. |
| Constraint | Security and confidentiality: [data rules](methodology.md#testbed-and-data), [isolation](methodology.md#harnesses-and-models) and [security checks](methodology.md#measurement) apply to every overlay component and every run. |
| Deferred | Specialization by project type, until a base overlay exists. |

## Hypotheses

The hypotheses close the [state of the art](../1-state-of-the-art/README.md) ([decision 0007](../decisions/0007-reframing-and-clean-up.md)). The state-of-the-art rerun writes them.
