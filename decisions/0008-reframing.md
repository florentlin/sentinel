# 0008 — Reframing

- Date: 2026-11-12
- Status: accepted (project owner, decisions of 2026-11-10 to 2026-11-12)

## Context

The challenge of 2026-11-06 ([reports](../reviews/2026-11-06/claude-fable/)) raised 28 blocking points. [Decision 0007](0007-reframing-and-clean-up.md) archived the POC design and sent the framing, root and decision points to a reframing. The owner took seven decisions, D1 to D7, between 2026-11-10 and 2026-11-12. Each resolves challenge points listed in `REFRAMING.md`, deleted with this decision; its last version stays in the git history.

## Decision

| # | Decision | Written in |
|---|---|---|
| D1 | The object of study is overlays built on existing harnesses and portable across them, for projects. Harness and model are chosen, not built. | [Problem statement](../0-framing/problem-statement.md#object-of-study) |
| D2 | One term per concept: harness, overlay, configuration, orchestrator, judge, grader; lift is the difference between two named configurations. Crutch and environment leave the framing. | [Glossary](../0-framing/glossary.md) |
| D3 | Seven research questions: memory, judge, portability and evaluation at the core; coordination, durability and external skills secondary. Security is a constraint; specialization is deferred. Hypotheses close the state of the art. | [Problem statement](../0-framing/problem-statement.md#research-questions) |
| D4 | Claude Code, Codex, and a third harness for low-cost models, including the Chinese frontier models. A vendor's harness runs only its vendor's models. Configurations are compared, references first. | [Methodology](../0-framing/methodology.md#harnesses-and-models) |
| D5 | This repository first; replays of public project histories as main evidence; public benchmarks for references; a scripted user. Real client projects later, under a data rule. | [Methodology](../0-framing/methodology.md#testbed-and-data) |
| D6 | Per-task results, compared between configurations on the same tasks, pairwise and on a cost–quality plane; power analysis; automatic checks, then a blind grader from another model family; components measured one at a time. | [Methodology](../0-framing/methodology.md#measurement) |
| D7 | ADR format with alternatives; one source rule; third-party tools read before installation; snapshots and frozen test material; batch plans tagged before the first run; model timeline, milestone tags, a challenge run at each new frontier model. Test material and held-out sets never go on the documentation site, which extends item 4 of [0006](0006-documentation-site.md). | [AGENTS.md](../AGENTS.md) |

## Alternatives considered

| Alternative | Not retained because |
|---|---|
| An in-house harness for the direct API | Existing harnesses are strong, and the project runs part-time. Portability through a harness the project writes is true by construction. |
| "Outer harness" or "user harness" for the overlay | Both keep the word "harness", which carried three senses in version 1.3. |
| Keeping the nine research questions of version 1.3 | Too broad for one part-time owner. Economics becomes dimensions of every result; model adaptation becomes part of the judge. |
| Two models per harness, or the same model on three harnesses | Doubles every run. A model from another vendor inside a vendor's CLI loses features. Configurations are compared within a harness instead. |
| The fictional scenario as main evidence | Written by the model's author; the owner is not convinced by it. Public project histories give real multi-session work without client data. |
| A single lift figure with a fixed 3-point noise floor | Runs with several models have no "same model" reference, and one figure hides the trade-off between cost and quality. The noise floor came from suites of hundreds of tasks. |

## Consequences

- Framing version 2.0; tag `framing-2026-11-12`.
- Before the counter-review, `tools/challenge.py` reads the JSON after any warning line the CLI prints, names report folders by exact model ID, and records the commit reviewed; a Codex runner is added. Both are tested before use. Claude Code 2.1.318 runs `claude-fable-5-2` only by full ID.
- The state-of-the-art rerun follows RQ1 to RQ7, creates `1-state-of-the-art/models.md`, and covers:
  - memory designs of ChatGPT, the Claude apps and Codex, and what an overlay memory must do to replace native memory (capture, recall, correction, forgetting);
  - per harness: how to switch off native memory, whether a hook can change a running session's model, how to block updates during a batch;
  - candidates for the third harness (OpenCode, Hermes, DeepSeek Harness) and whether the chat apps can be run by script;
  - Chinese frontier models: versions, prices, API terms, regions where data is processed;
  - testbed pieces: public project histories with tests, benchmarks for changing requirements and conflicting timelines, simulated users;
  - routing per subtask, prompt optimization against a grader (DSPy, GEPA), how each harness installs and updates external skills;
  - the owner's hypothesis that skills improve results only when tasks are highly similar;
  - the points of version 1.3 about hypotheses (H1 to H8), and whether Claude Code reads `AGENTS.md` without `CLAUDE.md`.
- Parked: classifying overlay components as guides (acting before the agent) and sensors (checking after it).
