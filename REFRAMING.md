# Reframing agenda — 2026-11-09

Delete once the reframing is done. Results go to `0-framing/` and `decisions/` ([0007](decisions/0007-reframing-and-clean-up.md)). Challenge points are cited as `report#point` from the [2026-11-06 reports](reviews/2026-11-06/claude-fable/): `01#4` is point 4 of `01-problem-statement.md`.

## State (2026-11-10)

- D1, D2 and D3 are decided.
- D4: proposal written ([D4: proposal](#d4-proposal)); next step is the owner's review.
- D5, D6 and D7 are open, in that order.
- After the decisions: rewrite `0-framing/` and record an ADR, then the counter-review of the new framing (Claude Code with `claude-fable-5-2` by full ID, Codex with Sol), then the state-of-the-art rerun.
- Before the next run of `tools/challenge.py`: parse the JSON after any warning line the CLI prints (Claude Code 2.1.318 prints one for `claude-fable-5-2`), and name report folders by the exact model ID.

## Owner's direction (2026-11-06 to 2026-11-10)

- Build around existing harnesses (Claude Code, Codex, Hermes). No in-house harness.
- Three methods: the Claude Code CLI, the Codex CLI, and a low-cost model such as DeepSeek. Which harness runs the low-cost model is open, and so is OpenCode's place.
- Topics: a model-selection judge per task; memory, covering user preferences across tools and project context by scope and type.
- A general memory system, shared across harnesses, is a must for the overlay. Reference designs: Claude, ChatGPT, Codex.
- The fictional scenario does not convince.
- Hypotheses belong to the state of the art, not to the framing.

## Decisions, in order

| # | Decision | Proposal | Points | Status |
|---|---|---|---|---|
| D1 | Object of study | Overlays built on existing harnesses and portable across them, for projects. A project is a series of tasks toward one goal, spread over many sessions, drawing on shared knowledge: documents, decisions, conventions. Harness and model are chosen factors, not built. | [00#1](reviews/2026-11-06/claude-fable/00-root.md), [01#4](reviews/2026-11-06/claude-fable/01-problem-statement.md), [22#1](reviews/2026-11-06/claude-fable/22-decisions.md) ([detail](#d1-challenge-points)) | Decided 2026-11-10 |
| D2 | Terms | Model, agent, harness, bare harness, overlay, system, lift, project, session, task, memory (native or overlay), role (job titles are reference points, not a closed list), judge (runtime decisions, routing included), grader (evaluation). Crutch and environment leave the framing. "Protocol" means only the evaluation protocol. Chat apps count as harnesses by definition. | [03#1–7](reviews/2026-11-06/claude-fable/03-glossary.md), [03#9–15](reviews/2026-11-06/claude-fable/03-glossary.md) ([detail](#d2-challenge-points)); [03#8](reviews/2026-11-06/claude-fable/03-glossary.md) goes to the state of the art | Decided 2026-11-10 |
| D3 | Research questions and scope | Four core questions, ranked: memory, judge, portability, evaluation method. Three secondary: coordination, durability, external skills. Economics, model adaptation, specialization and security are folded in, deferred or turned into constraints ([proposal](#d3-proposal)). | [01#4](reviews/2026-11-06/claude-fable/01-problem-statement.md), [01#12–15](reviews/2026-11-06/claude-fable/01-problem-statement.md) ([detail](#d3-challenge-points)); [01#1–3](reviews/2026-11-06/claude-fable/01-problem-statement.md) and [01#5–11](reviews/2026-11-06/claude-fable/01-problem-statement.md) go to the state of the art with the hypotheses | Decided 2026-11-10 |
| D4 | Methods and access | Claude Code, Codex, and a third open multi-provider harness for the low-cost model, chosen by a loading test ([proposal](#d4-proposal)). | [00#2–4](reviews/2026-11-06/claude-fable/00-root.md), [00#6](reviews/2026-11-06/claude-fable/00-root.md), [00#8](reviews/2026-11-06/claude-fable/00-root.md), [00#10](reviews/2026-11-06/claude-fable/00-root.md), [02#2](reviews/2026-11-06/claude-fable/02-methodology.md), [02#9](reviews/2026-11-06/claude-fable/02-methodology.md), [07#1–2](reviews/2026-11-06/claude-fable/07-a3-agnosticism.md), [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md), [22#8](reviews/2026-11-06/claude-fable/22-decisions.md) ([detail](#d4-challenge-points)) | Open |
| D5 | Testbed | Which tasks produce the evidence: fictional scenario, anonymized real projects (agency client projects, for example), public benchmarks, this repository. A data-protection rule for each. | [00#7](reviews/2026-11-06/claude-fable/00-root.md), [02#6](reviews/2026-11-06/claude-fable/02-methodology.md), [02#7](reviews/2026-11-06/claude-fable/02-methodology.md), [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md), [22#5](reviews/2026-11-06/claude-fable/22-decisions.md) | Open |
| D6 | Measurement method | The reference is the bare harness with a clean user configuration. Harness lift and overlay lift are reported apart. Tokens are the primary cost measure. A power analysis replaces the fixed noise floor. The grader comes from another model family and grades blind. The lift has several dimensions; one-at-a-time ablation has stated limits. Exit criteria per phase. Native automatic memory is off in every run, except in a condition that measures it. | [02#1–5](reviews/2026-11-06/claude-fable/02-methodology.md), [02#8](reviews/2026-11-06/claude-fable/02-methodology.md), [02#10–14](reviews/2026-11-06/claude-fable/02-methodology.md), [06#1](reviews/2026-11-06/claude-fable/06-a2-evolving-context.md), [11#1](reviews/2026-11-06/claude-fable/11-a7-evaluation.md) | Open |
| D7 | Repository rules | ADR format gains "Alternatives considered". The capture-bench rule is reworded. One source-verification rule. Dating: one timeline of frontier model releases; a dated git tag at each milestone; each challenge report records the exact model ID and the commit it reviewed. A new frontier model triggers a challenge run. | [00#5](reviews/2026-11-06/claude-fable/00-root.md), [02#15](reviews/2026-11-06/claude-fable/02-methodology.md), [22#2](reviews/2026-11-06/claude-fable/22-decisions.md) | Open |

## D1: challenge points

| Point | Severity | Challenge | Resolution |
|---|---|---|---|
| [00#1](reviews/2026-11-06/claude-fable/00-root.md) | blocking | The new direction (three methods, an own harness, OpenCode open) is recorded nowhere, and the own harness has no specification. | No own harness: harness and model are chosen factors. An ADR records the direction when the framing is rewritten. |
| [01#4](reviews/2026-11-06/claude-fable/01-problem-statement.md) | blocking | With an own harness on the direct API, portability (H3) is true by construction. | No own harness: portability is measured across existing harnesses. |
| [22#1](reviews/2026-11-06/claude-fable/22-decisions.md) | blocking | No ADR for the new direction, which contradicts "no in-house orchestrator" (0002). | "No in-house harness" stays. Same ADR as [00#1](reviews/2026-11-06/claude-fable/00-root.md). |

## D2: challenge points

| Point | Severity | Challenge | Resolution |
|---|---|---|---|
| [03#1](reviews/2026-11-06/claude-fable/03-glossary.md) | blocking | "Harness" has three senses: the CLI, the whole system, the overlay. | Three terms: harness (the program), overlay, system. |
| [03#2](reviews/2026-11-06/claude-fable/03-glossary.md) | blocking | A role is "held by a human", but agents hold roles in the planned runs. | Held by a human or an agent. Job titles are reference points, not a closed list. |
| [03#3](reviews/2026-11-06/claude-fable/03-glossary.md) | blocking | Crutch and environment are defined by H5's prediction: perishable, durable. | Both leave the framing. |
| [03#4](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "Decision model" repeats a vendor description of Jev. | Judge, defined by function: typed decisions at fixed points of a session. |
| [03#5](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "Model" names the LLM, a classifier, an axis and model v0. "System" is undefined. | Model is the LLM only. System is defined. Model v0 is archived. |
| [03#6](reviews/2026-11-06/claude-fable/03-glossary.md) | major | The prompt-cache price ratio is outdated. | No price in the glossary. |
| [03#7](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "Protocol" names both overlay procedures and the evaluation protocol. | Protocol means the evaluation protocol; overlay procedures are skills. |
| [03#8](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "Expectation error", the measure of H1, is undefined. | Goes to the state of the art with the hypotheses. |
| [03#9](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "AGENTS.md is read natively by most tools" overstates. | No support claim in the glossary. |
| [03#10](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "Overlay" describes model v0 itself; model v0 and the "heavy overlay" condition are not told apart. | Overlay: everything added to a harness without changing its code. Model v0, OmO and BMAD are all overlays. |
| [03#11](reviews/2026-11-06/claude-fable/03-glossary.md) | major | "Role view" and "project state" do not match the template. | Archived with model v0. |
| [03#12](reviews/2026-11-06/claude-fable/03-glossary.md) | minor | Terms used by the hypotheses and the method are missing: lift, hook, stratum… | Added: bare harness, lift, project, session, task, memory, judge, grader. Method terms come with D6; terms of the archived POC leave with it. |
| [03#13](reviews/2026-11-06/claude-fable/03-glossary.md) | minor | Skill calls the Agent Skills specification a "standard". | "Specification". |
| [03#14](reviews/2026-11-06/claude-fable/03-glossary.md) | minor | Reasoning effort is called a "thinking budget"; defaults differ by provider. | A discrete level set per request; values and defaults per provider. |
| [03#15](reviews/2026-11-06/claude-fable/03-glossary.md) | minor | The glossary defines terms that nothing uses. | The rewritten glossary holds only terms the framing uses. |

## D3: proposal

| RQ | Axis | Question | Rank |
|---|---|---|---|
| RQ1 | Memory | How should an overlay keep project and user knowledge across sessions and harnesses, so that it stays reliable when information changes or contradicts itself? Sub-questions: what to store, at which level (user, team, project, folder), in which form, how it is loaded, what happens to native memory. | Core, 1 |
| RQ2 | Judge | At which points of a session does a judge give a lift (routing, skills to load, retry or stop, permission requests), and when should it hand over to a larger model or a human? | Core, 2 |
| RQ3 | Portability | Which parts of an overlay work unchanged across harnesses, and which need an adapter per harness? | Core, 3 |
| RQ4 | Evaluation | How to measure an overlay's lift, separately from the harness and the model? The answer is a method, applied by every other question. | Core, method |
| RQ5 | Coordination | How do roles, human or agent, share project knowledge without overloading each other's context? | Secondary: the team level of RQ1 |
| RQ6 | Durability | How does an overlay's lift change as models improve? | Secondary: RQ4 replayed on new models |
| RQ7 | External skills | When does a skill written by others give a lift, and how is it kept safe and current? | Secondary |

| Former question | Becomes |
|---|---|
| Economics | Tokens and time are dimensions of the lift, measured in every question. |
| Model adaptation | Part of RQ2: routing chooses model and effort. |
| Base and specialization | Deferred until a base overlay exists. |
| Security and confidentiality | A constraint in the scope: rules that every overlay component and every run follow; data rules in D5. Proposed rule, if external skills are used: an external skill enters only as a pinned snapshot (repository, commit, license), reviewed and tested before each update. |

Scope: overlays on existing harnesses, for projects (D1). Excluded: building a harness, training or fine-tuning models, agents deployed in production. The context section of the problem statement is rewritten for projects in general. The "envisioned form" section (three layers and their lifespans) leaves the framing. The state-of-the-art rerun is organized by these questions.

## D3: challenge points

| Point | Severity | Challenge | Resolution |
|---|---|---|---|
| [01#4](reviews/2026-11-06/claude-fable/01-problem-statement.md) | blocking | Portability is true by construction with an own harness; the list of harnesses in RQ3 is stale. | D1 removes the own harness. RQ3 names no harness; D4 chooses them. |
| [01#12](reviews/2026-11-06/claude-fable/01-problem-statement.md) | major | H1 and H2 promise "fewer" errors with no minimal detectable effect. | The hypotheses go to the state of the art; the power analysis goes to D6. |
| [01#13](reviews/2026-11-06/claude-fable/01-problem-statement.md) | major | "The state of the art confirms" the three-layer separation, and the lifespans are stated as facts. | The envisioned form leaves the framing. |
| [01#14](reviews/2026-11-06/claude-fable/01-problem-statement.md) | major | The lift needs a bare reference, undefined for an own harness. | Bare harness defined in D2; method details in D6. |
| [01#15](reviews/2026-11-06/claude-fable/01-problem-statement.md) | minor | "AI agents are effective on isolated tasks" is unsourced. | The context section is rewritten without unsourced claims. |

## D4: proposal

| Item | Proposal |
|---|---|
| Harnesses | Claude Code and Codex. A third, open and multi-provider, runs the low-cost model: OpenCode, Hermes or DeepSeek Harness (in preview, [tools](1-state-of-the-art/tools.md)). A test chooses it: does each candidate load the overlay (instructions, skills, memory) as the other two do? |
| Models | At least two models of different capability per harness. The third harness also runs one model that Claude Code or Codex runs, which separates the harness's effect from the model's. No model from another vendor inside a vendor CLI. |
| Access | Claude Code and Codex on the owner's subscriptions, for fictional or public data only. The third harness on API keys, with a budget cap per batch set after a pilot. Anthropic forbids third-party tools on the Claude subscription ([A3](1-state-of-the-art/a3-agnosticism.md) finding 6). |
| Versions | Exact harness version and model ID recorded per run. No harness update during a batch; how to block updates is to be verified per harness. |
| Isolation | Each run starts without user-level overlay and with an explicit permission mode, as `tools/challenge.py` does (`--safe-mode`, `--restricted`, `dontAsk` with an allow list). Codex: `--ignore-user-config`, `--ephemeral`. Native automatic memory off (D6). |
| Machine | The owner's Windows machine. Scripts in Python. Skills copied into each harness's folder by a script: Git on this machine turns symbolic links into text files. |
| Chat apps | In scope for RQ1, as places where user memory lives (import, export). Not measured harnesses, unless they can be run by script (to verify). |

## D4: challenge points

| Point | Severity | Challenge | Resolution |
|---|---|---|---|
| [00#2](reviews/2026-11-06/claude-fable/00-root.md) | major | "No API keys" contradicts running DeepSeek in Claude Code and Codex; Claude Code turns tool search off with a foreign endpoint. | No model from another vendor inside a vendor CLI. API keys only for the third harness. |
| [00#3](reviews/2026-11-06/claude-fable/00-root.md) | major | Model and harness are crossed only through DeepSeek; one model per harness. | At least two models per harness; the third harness shares one model with another harness. |
| [00#4](reviews/2026-11-06/claude-fable/00-root.md) | major | Cost bases differ per method; subscription limits turn time into waiting time. | Comparisons in tokens (D6). |
| [00#6](reviews/2026-11-06/claude-fable/00-root.md) | major | Runs are on Windows: the skills link becomes a text file, and the capture scripts are bash. | Python scripts; skills copied by a script, not linked. |
| [00#8](reviews/2026-11-06/claude-fable/00-root.md) | minor | The $30 cap does not match the $11–$50 estimate. | A budget cap per batch, set after a pilot. |
| [00#10](reviews/2026-11-06/claude-fable/00-root.md) | minor | Model names are outdated. | Exact model ID recorded per run; the timeline (D7) dates it. |
| [02#2](reviews/2026-11-06/claude-fable/02-methodology.md) | blocking | "Model fixed" does not hold across harnesses: crossing only through DeepSeek, and each harness adapts to the model. | The third harness shares a model with another harness; harness version and model ID recorded per run. |
| [02#9](reviews/2026-11-06/claude-fable/02-methodology.md) | major | Replays need pinned versions, but the CLIs update themselves. | No harness update during a batch. |
| [07#1](reviews/2026-11-06/claude-fable/07-a3-agnosticism.md) | blocking | DeepSeek's Anthropic-format endpoint ignores cache control, effort and MCP; Claude Code behaves differently with it. | No model from another vendor inside a vendor CLI. |
| [07#2](reviews/2026-11-06/claude-fable/07-a3-agnosticism.md) | blocking | The direct-API method is undefined. | No direct-API method: the low-cost model runs in an existing harness (D1). |
| [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md) | blocking | Personal subscriptions, a long-lived token in containers and headless permission modes contradict the security rules; real tickets on consumer plans. | Subscriptions for fictional or public data only; no token in containers; explicit permission mode per run; real data under D5 terms. |
| [22#8](reviews/2026-11-06/claude-fable/22-decisions.md) | major | The whole-folder skills link is undocumented and breaks on Windows. | Skills copied into each harness's folder by a script. |

## Topics for the state-of-the-art rerun

- Memory designs of ChatGPT, the Claude apps and Codex. [A2](1-state-of-the-art/a2-evolving-context.md) finding 9 covers Claude Code's auto memory, Letta, Basic Memory and Beads only.
- Per harness: how to switch off native automatic memory, whether a hook can change a running session's model, and how to block updates during a batch.
- Candidates for the third harness: OpenCode, Hermes (absent from the state of the art), DeepSeek Harness. Whether the chat apps can be run by script.
- What an overlay memory must do to replace native automatic memory on each harness: capture during a session, recall, correction, forgetting.
- Owner's hypothesis (2026-11-10): skills give a lift only when tasks are highly similar.
- External skills: how each harness installs and updates them (plugin marketplaces, automatic updates, version pinning). Rankings such as [skillleaderboard.com](https://www.skillleaderboard.com/methodology) order GitHub repositories by stars, with no evaluation (checked 2026-11-10).

## Parked

- Guides (act before the agent) and sensors (check after it): words to classify overlay components, not needed now.
