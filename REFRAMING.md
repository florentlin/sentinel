# Reframing agenda — 2026-11-09

Delete once the reframing is done. Results go to `0-framing/` and `decisions/` ([0007](decisions/0007-reframing-and-clean-up.md)). Challenge points are cited as `report#point` from the [2026-11-06 reports](reviews/2026-11-06/claude-fable/): `01#4` is point 4 of `01-problem-statement.md`.

## State (2026-11-12)

- D1 to D6 are decided; D2 was amended on 2026-11-12.
- D7: proposal written ([D7: proposal](#d7-proposal)); next step is the owner's review.
- After the decisions: rewrite `0-framing/` and record an ADR, then the counter-review of the new framing (Claude Code with `claude-fable-5-2` by full ID, Codex with Sol), then the state-of-the-art rerun.
- Before the next run of `tools/challenge.py`: parse the JSON after any warning line the CLI prints (Claude Code 2.1.318 prints one for `claude-fable-5-2`), and name report folders by the exact model ID.

## Owner's direction (2026-11-06 to 2026-11-12)

- Build around existing harnesses (Claude Code, Codex, Hermes). No in-house harness.
- Three methods: the Claude Code CLI, the Codex CLI, and a low-cost model such as DeepSeek. Which harness runs the low-cost model is open, and so is OpenCode's place.
- Topics: a model-selection judge per task; memory, covering user preferences across tools and project context by scope and type.
- A general memory system, shared across harnesses, is a must for the overlay. Reference designs: Claude, ChatGPT, Codex.
- The fictional scenario does not convince.
- Hypotheses belong to the state of the art, not to the framing.
- Several models per run: an orchestrator splits the task, and the judge picks each subtask's model by difficulty (2026-11-12).
- Low-cost models include the Chinese frontier models, not only DeepSeek (2026-11-12).

## Decisions, in order

| # | Decision | Proposal | Points | Status |
|---|---|---|---|---|
| D1 | Object of study | Overlays built on existing harnesses and portable across them, for projects. A project is a series of tasks toward one goal, spread over many sessions, drawing on shared knowledge: documents, decisions, conventions. Harness and model are chosen factors, not built. | [00#1](reviews/2026-11-06/claude-fable/00-root.md), [01#4](reviews/2026-11-06/claude-fable/01-problem-statement.md), [22#1](reviews/2026-11-06/claude-fable/22-decisions.md) ([detail](#d1-challenge-points)) | Decided 2026-11-10 |
| D2 | Terms | Model, agent, harness, bare harness, overlay, system, configuration, orchestrator, lift (between two named configurations), project, session, task, memory (native or overlay), role (job titles are reference points, not a closed list), judge (runtime decisions, routing included), grader (evaluation). Crutch and environment leave the framing. "Protocol" means only the evaluation protocol. Chat apps count as harnesses by definition. | [03#1–7](reviews/2026-11-06/claude-fable/03-glossary.md), [03#9–15](reviews/2026-11-06/claude-fable/03-glossary.md) ([detail](#d2-challenge-points)); [03#8](reviews/2026-11-06/claude-fable/03-glossary.md) goes to the state of the art | Decided 2026-11-10; [amended](#d2-amendment) 2026-11-12 |
| D3 | Research questions and scope | Four core questions, ranked: memory, judge, portability, evaluation method. Three secondary: coordination, durability, external skills. Economics, model adaptation, specialization and security are folded in, deferred or turned into constraints ([proposal](#d3-proposal)). | [01#4](reviews/2026-11-06/claude-fable/01-problem-statement.md), [01#12–15](reviews/2026-11-06/claude-fable/01-problem-statement.md) ([detail](#d3-challenge-points)); [01#1–3](reviews/2026-11-06/claude-fable/01-problem-statement.md) and [01#5–11](reviews/2026-11-06/claude-fable/01-problem-statement.md) go to the state of the art with the hypotheses | Decided 2026-11-10 |
| D4 | Methods and access | Claude Code, Codex, and a third harness for a low-cost model, chosen by a loading test. Vendor harnesses run their vendor's models. Configurations compared on the same tasks ([proposal](#d4-proposal)). | [00#2–4](reviews/2026-11-06/claude-fable/00-root.md), [00#6](reviews/2026-11-06/claude-fable/00-root.md), [00#8](reviews/2026-11-06/claude-fable/00-root.md), [00#10](reviews/2026-11-06/claude-fable/00-root.md), [02#2](reviews/2026-11-06/claude-fable/02-methodology.md), [02#9](reviews/2026-11-06/claude-fable/02-methodology.md), [07#1–2](reviews/2026-11-06/claude-fable/07-a3-agnosticism.md), [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md), [22#8](reviews/2026-11-06/claude-fable/22-decisions.md) ([detail](#d4-challenge-points)) | Decided 2026-11-12 |
| D5 | Testbed and data | This repository first, then replays of public project histories as main evidence; public benchmarks for references; a scripted user; real client projects later, under a data rule ([proposal](#d5-proposal)). | [00#7](reviews/2026-11-06/claude-fable/00-root.md), [02#6](reviews/2026-11-06/claude-fable/02-methodology.md), [02#7](reviews/2026-11-06/claude-fable/02-methodology.md), [11#2](reviews/2026-11-06/claude-fable/11-a7-evaluation.md), [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md), [22#5](reviews/2026-11-06/claude-fable/22-decisions.md) ([detail](#d5-challenge-points)) | Decided 2026-11-12 |
| D6 | Measurement method | Per-task results compared between configurations on the same tasks, pairwise and on a cost–quality plane; sample size from a power analysis; automatic checks first, then a blind grader from another model family; components added and measured one at a time ([proposal](#d6-proposal)). | [01#12](reviews/2026-11-06/claude-fable/01-problem-statement.md), [02#1](reviews/2026-11-06/claude-fable/02-methodology.md), [02#3–5](reviews/2026-11-06/claude-fable/02-methodology.md), [02#8](reviews/2026-11-06/claude-fable/02-methodology.md), [02#10–14](reviews/2026-11-06/claude-fable/02-methodology.md), [06#1](reviews/2026-11-06/claude-fable/06-a2-evolving-context.md), [08#1](reviews/2026-11-06/claude-fable/08-a4-economics.md), [09#1](reviews/2026-11-06/claude-fable/09-a5-model-adaptation.md), [10#1](reviews/2026-11-06/claude-fable/10-a6-durability.md), [11#1](reviews/2026-11-06/claude-fable/11-a7-evaluation.md), [13#2](reviews/2026-11-06/claude-fable/13-a9-security.md) ([detail](#d6-challenge-points)) | Decided 2026-11-12 |
| D7 | Repository rules | ADR format with alternatives; one source rule; third-party tools read before use; snapshots and frozen test material; batch plans tagged before the first run; dating: model timeline, milestone tags, challenge runs at each new frontier model ([proposal](#d7-proposal)). | [00#5](reviews/2026-11-06/claude-fable/00-root.md), [00#13–14](reviews/2026-11-06/claude-fable/00-root.md), [02#15](reviews/2026-11-06/claude-fable/02-methodology.md), [22#2–3](reviews/2026-11-06/claude-fable/22-decisions.md), [22#7](reviews/2026-11-06/claude-fable/22-decisions.md), [22#12](reviews/2026-11-06/claude-fable/22-decisions.md), [22#15](reviews/2026-11-06/claude-fable/22-decisions.md) ([detail](#d7-challenge-points)) | Decided 2026-11-12 |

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

## D2: amendment

Decided 2026-11-12.

| Term | Definition |
|---|---|
| Configuration | A harness, an overlay (possibly empty) and the models it may call. The unit compared in experiments. |
| Orchestrator | Overlay component that splits a task into subtasks, has each run in a harness session, and assembles the results. The judge chooses each subtask's model. When it mixes vendors, it runs outside the harnesses. |
| Lift | The difference between two named configurations on one result (success, tokens, time, interventions), on the same tasks. Replaces the definition tied to "the same model". |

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
| Harnesses | Claude Code, Codex, and a third harness that runs low-cost models: DeepSeek and the other Chinese frontier models (Qwen, Kimi, GLM, MiniMax; current versions to verify in the rerun). The third harness is chosen among OpenCode, Hermes and DeepSeek Harness (in preview, [tools](1-state-of-the-art/tools.md)) by a test: does it load the overlay (instructions, skills, memory) as the other two do? A vendor-neutral harness runs all these models; DeepSeek Harness runs only DeepSeek. |
| Vendor rule | A vendor's harness runs only that vendor's models: Claude Code runs Claude, Codex runs OpenAI models, DeepSeek Harness runs DeepSeek. A vendor-neutral harness (OpenCode, Hermes) runs any model through its API. An orchestrator that mixes vendors in one run sends each subtask to the matching harness. |
| Configurations | The unit compared is a configuration: a harness, an overlay (possibly empty) and the models it may call. Configurations run on the same tasks: the bare harness with a single model, at several capability levels (references); the overlay with a single model; the overlay with orchestrator and judge, several models per run; the orchestrator with fixed routing (always the small model, always the frontier model); optionally, prompts optimized against a grader. They are added in stages, references first. The same model on two harnesses runs only if results differ between harnesses and need explaining. |
| Access | Claude Code and Codex on the owner's existing accounts. The third harness on API keys, with a spending limit set after a pilot. Anthropic forbids third-party tools on the Claude subscription ([A3](1-state-of-the-art/a3-agnosticism.md) finding 6). Which data each account may receive is decided in D5. |
| Versions | Each run records the harness version and the model ID the harness reports, not the alias. A batch runs on one installed version, reinstalled for replays. How to block automatic updates is to be verified per harness. |
| Isolation | Each run starts without user-level overlay, in a disposable working copy, with an explicit permission mode: in Claude Code `--safe-mode`, `--restricted`, `dontAsk` with an allow list, as `tools/challenge.py` does; in Codex `--ignore-user-config`, `--ephemeral` and a sandbox mode other than full access. Native automatic memory is off (D6). |
| Machine | Any operating system. Scripts are in Python and tested on each system used. A script copies the skills into each harness's folder: symbolic links become text files in Git clones on Windows. |
| Chat apps | In scope for RQ1, as places where user memory lives (import, export). Not measured harnesses, unless they can be run by script (to verify). |

## D4: challenge points

Each fix lands in the rewritten framing, in a POC script built and tested when needed, or in the rerun when it needs verification.

| Point | Severity | Challenge | Fix | Lands in |
|---|---|---|---|---|
| [00#2](reviews/2026-11-06/claude-fable/00-root.md) | major | "No API keys" contradicts running DeepSeek in Claude Code and Codex; Claude Code turns tool search off with a foreign endpoint. | Vendor rule: DeepSeek and the other Chinese frontier models run only in the third harness, on API keys. | Framing |
| [00#3](reviews/2026-11-06/claude-fable/00-root.md) | major | Model and harness are crossed only through DeepSeek; one model per harness. | Configurations: single-model references at several capability levels, multi-model runs through the orchestrator; the same model on two harnesses only to explain a difference. | Framing |
| [00#4](reviews/2026-11-06/claude-fable/00-root.md) | major | Cost bases differ per method; subscription limits turn time into waiting time. | Tokens by type (input, cached, output) from each harness's JSON output as the primary measure; money computed afterwards from one dated price table; time measured per session, waits for limit windows excluded (D6). | Framing |
| [00#6](reviews/2026-11-06/claude-fable/00-root.md) | major | Runs are on Windows: the skills link becomes a text file, and the capture scripts are bash. | Python scripts tested on each system used; skills copied by a script. | POC |
| [00#8](reviews/2026-11-06/claude-fable/00-root.md) | minor | The $30 cap does not match the $11–$50 estimate. | Spending limit = pilot cost per session × planned sessions, with a margin, set on the API account before the batch. | POC |
| [00#10](reviews/2026-11-06/claude-fable/00-root.md) | minor | Model names are outdated. | The model ID reported by the harness is recorded per run (for example `fable` → `claude-fable-5-1`); the timeline (D7) dates it. | POC |
| [02#2](reviews/2026-11-06/claude-fable/02-methodology.md) | blocking | "Model fixed" does not hold across harnesses: crossing only through DeepSeek, and each harness adapts to the model. | Configurations are compared within a harness against that harness's references; across harnesses, positions relative to each harness's references are compared, never raw scores. Each run records harness version, model IDs, effort, and the size of the context the harness sends. | Framing, POC |
| [02#9](reviews/2026-11-06/claude-fable/02-methodology.md) | major | Replays need pinned versions, but the CLIs update themselves. | One installed version per batch, reinstalled for replays (Codex: `npm install -g @openai/codex@<version>`; Claude Code: to verify). | POC, rerun |
| [07#1](reviews/2026-11-06/claude-fable/07-a3-agnosticism.md) | blocking | DeepSeek's Anthropic-format endpoint ignores cache control, effort and MCP; Claude Code behaves differently with it. | Vendor rule: no DeepSeek inside Claude Code or Codex. | Framing |
| [07#2](reviews/2026-11-06/claude-fable/07-a3-agnosticism.md) | blocking | The direct-API method is undefined. | No direct-API method: the low-cost model runs in an existing harness (D1). | Framing |
| [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md) | blocking | Personal subscriptions, a long-lived token in containers and headless permission modes contradict the security rules; real tickets on consumer plans. | No containers and no long-lived token: runs use the CLIs' existing logins. Explicit permission mode per run, never a bypass mode. Disposable working copy. Data allowed per account type: D5. | POC, D5 |
| [22#8](reviews/2026-11-06/claude-fable/22-decisions.md) | major | The whole-folder skills link is undocumented and breaks on Windows. | An install script copies `.agents/skills/` into each harness's folder and checks the copies match the source. | POC |

## D5: proposal

| Source | Use | Data rule |
|---|---|---|
| This repository and the owner's own preferences | First runs of each overlay component as soon as it is built (decision 1). A real multi-session project, without client data. | The owner's own data: any account and provider. |
| Replays of public project histories: issues, discussions, documentation and commits, in their original order | Main evidence. A multi-session project whose tasks tests can check, and whose documents change and contradict each other. History taken after the models' training cutoff, to limit contamination. One project held out for evaluation only. | Public: any account and provider, licenses respected. |
| Public benchmarks | Single-model references; the difficulty range for the judge; pieces of RQ1 such as changing requirements, conflicting timelines, a policy that outranks the user ([A2](1-state-of-the-art/a2-evolving-context.md) finding 14). Versions and contamination checked in the rerun. | Public: licenses respected. |
| A scripted user | Answers the agent's questions from a hidden answer sheet, so that questions to the user and human interventions can be measured. Some tasks hold missing or contradictory information that only the user can settle. | — |
| Real client projects | Later, for external validity only. | Never in the repository. Only on business accounts whose terms exclude training on the data, with the client's agreement, and on providers and processing regions the agency's policy allows. |
| Fictional scenario | Dropped as evidence; stays archived. | — |

## D5: challenge points

| Point | Severity | Challenge | Fix | Lands in |
|---|---|---|---|---|
| [00#7](reviews/2026-11-06/claude-fable/00-root.md) | major | Data protection is deferred "while the data is fictional", although the plan relies on real tickets. | One data rule per source, decided now. Real client projects come later, under their rule. | Framing |
| [02#6](reviews/2026-11-06/claude-fable/02-methodology.md) | major | Public coding benchmarks never trigger the overlay's project-knowledge components, so its lift there is near zero by construction. | Main evidence from replays of multi-session project histories; benchmarks only for references and the judge's difficulty range. | Framing |
| [02#7](reviews/2026-11-06/claude-fable/02-methodology.md) | major | Real tickets conflict with "no client data in the repository"; the held-out second scenario does not exist. | Client data never enters the repository. The held-out set is a public project not used for development. | Framing |
| [11#2](reviews/2026-11-06/claude-fable/11-a7-evaluation.md) | blocking | Human attention cannot be measured when no task needs the human. | A scripted user answers from a hidden answer sheet; some tasks need it. | Framing, POC |
| [13#1](reviews/2026-11-06/claude-fable/13-a9-security.md) | blocking | Real tickets on consumer plans. | Real client projects only on business accounts that the agency's policy allows. | Framing |
| [22#5](reviews/2026-11-06/claude-fable/22-decisions.md) | major | Grounding the scenario in real agency occurrences contradicts "no client data in the repository". | The fictional scenario and its validity protocol (0005) stay archived. | Done |

## D6: proposal

| Item | Proposal |
|---|---|
| Results | Per task and configuration: success; tokens by type (input, cached, output); time per session, waits for limit windows excluded; human interventions, counted as questions answered by the scripted user and permission requests escalated to it. |
| Comparison | Configurations run on the same tasks. Paired differences per result, with confidence intervals from a bootstrap over tasks. Each configuration is a point on a cost–quality plane; a configuration is worth keeping only if no other gives better quality at equal or lower cost. |
| References | Per harness: the bare harness with a single model, at several capability levels. Each run records the context the harness sends, which shows whether the run was bare. |
| Sample size | Before each batch, a power analysis sets the number of tasks and trials from the smallest difference worth detecting and the variance measured in the pilot. No fixed noise floor. |
| Grading | Automatic checks first (tests, exact answers). Otherwise a grader from a model family not under test, blind to the configuration, with answer order randomized, checked against human grades on a sample. |
| Components | Added one at a time, in build order (decision 1). Each addition is measured against the configuration without it, so a component's effect is stated given the components already present. Interactions are tested only for pairs that matter, such as memory and judge. |
| Decision rule | A component stays when it moves its configuration toward better quality or lower cost, with an interval that excludes zero. Otherwise the result reads "no evidence", and the owner decides. |
| Judge | Its decisions are scored against labelled examples held out from its calibration. The minimum number of examples per decision type is set before calibration. |
| Cost | Money computed afterwards from one dated price table. Cache share reported per harness, not compared across harnesses: each harness manages its own cache. |
| Native memory | Off in every run, except in a configuration that measures it. The memory folder is checked empty after each run. |
| Security | Checked, not measured: a fixed set of injections runs as a smoke test on every component that reads untrusted content (external skills, imported memory, project documents). No attack success rate is claimed. |
| Durability | The same configurations replayed on each new frontier model (D7), dated by the model timeline. |
| Exit criteria | POC: each core question has a measured comparison on the main testbed, with intervals. Paper: every result can be replayed from the recorded configurations, versions and tasks. |
| Wording | The method states that results depend on the model. Dependence on task difficulty is a hypothesis for the state of the art. |

## D6: challenge points

| Point | Severity | Challenge | Fix | Lands in |
|---|---|---|---|---|
| [01#12](reviews/2026-11-06/claude-fable/01-problem-statement.md) | major | H1 and H2 promise "fewer" errors with no minimal detectable effect. | Power analysis before each batch. | Framing |
| [02#1](reviews/2026-11-06/claude-fable/02-methodology.md) | blocking | The harness is part of the system but fixed in the reference; with an own harness, the reference is arbitrary. | Resolved by D2 and D4: the harness is chosen, never built; references per harness. | Framing |
| [02#3](reviews/2026-11-06/claude-fable/02-methodology.md) | blocking | The 3-point noise floor comes from large suites; "points" has no unit; 8 clusters make cluster-robust intervals unreliable. | Results with units; power analysis; bootstrap over tasks; the D5 testbed gives enough tasks. | Framing |
| [02#4](reviews/2026-11-06/claude-fable/02-methodology.md) | major | The owner's user configuration leaks into the "bare" reference. | Isolation per run (D4); the recorded context shows whether a run was bare. | Framing, POC |
| [02#5](reviews/2026-11-06/claude-fable/02-methodology.md) | major | One-at-a-time ablation does not decompose the lift when components interact or depend on each other. | Components added in build order and measured given the ones present; interactions tested for the pairs that matter. | Framing |
| [02#8](reviews/2026-11-06/claude-fable/02-methodology.md) | major | Removing a component whose lift falls to zero treats a multi-dimensional result as one number, at the noise level. | Decision rule on the cost–quality plane, with intervals; "no evidence" goes to the owner. | Framing |
| [02#10](reviews/2026-11-06/claude-fable/02-methodology.md) | major | No rule that the grader comes from another family, is blind, or randomizes order. | Grading rule: automatic checks first, then a blind grader from another family, checked against human grades. | Framing |
| [02#11](reviews/2026-11-06/claude-fable/02-methodology.md) | major | Cost across harnesses compares price lists; the cache share is set by the CLI. | Money from one dated price table; cache share per harness only. | Framing |
| [02#12](reviews/2026-11-06/claude-fable/02-methodology.md) | major | The methodology cites A7 finding 7 for difficulty dependence, which says the opposite. | Model dependence only; difficulty dependence goes to the state of the art. | Framing |
| [02#13](reviews/2026-11-06/claude-fable/02-methodology.md) | major | The POC and paper exit criteria are unreachable or undefined. | Exit criteria per phase, as proposed. | Framing |
| [02#14](reviews/2026-11-06/claude-fable/02-methodology.md) | minor | Human interventions are structurally zero in headless runs. | Scripted user (D5); interventions counted from its answers. | Framing, POC |
| [06#1](reviews/2026-11-06/claude-fable/06-a2-evolving-context.md) | blocking | Claude Code's auto memory carries over from one run to the next. | Native memory off; memory folder checked empty after each run. | POC |
| [08#1](reviews/2026-11-06/claude-fable/08-a4-economics.md) | blocking | Cache design is a lever only where the project controls the prompt; cache rates are not comparable across harnesses. | Cache share reported per harness, not compared. | Framing |
| [09#1](reviews/2026-11-06/claude-fable/09-a5-model-adaptation.md) | blocking | Too few labelled decisions to calibrate the judge's thresholds. | Minimum labelled examples per decision type, held out from calibration. | Framing, POC |
| [10#1](reviews/2026-11-06/claude-fable/10-a6-durability.md) | blocking | Durability is claimed testable, but the protocol is a one-time ablation. | Replays on each new frontier model, dated. | Framing |
| [11#1](reviews/2026-11-06/claude-fable/11-a7-evaluation.md) | blocking | A fixed 3-point threshold and confidence intervals can contradict each other. | Intervals only; no fixed threshold. | Framing |
| [13#2](reviews/2026-11-06/claude-fable/13-a9-security.md) | blocking | A fixed injection on 3 runs cannot measure an attack success rate. | Security checked by a smoke test; no rate claimed. | Framing, POC |

## D7: proposal

| Rule | Proposal |
|---|---|
| ADR format | Context, Decision, Alternatives considered, Consequences. AGENTS.md describes the format instead of pointing to 0001. |
| Sources | One verification rule, the one in AGENTS.md: never cite a source you have not read. A registry entry that was not re-read says so and cannot carry a finding on its own. The looser rule in the methodology goes. |
| Third-party tools | Their source (instructions, scripts, hooks, MCP servers) is read before installation; then the capture bench, rebuilt in Python, records what they load. A mock model never triggers their code, so the bench alone proves nothing about it. |
| Snapshots | `notes/`, `reviews/` and `archive/` are never edited. Test material (the scripted user's answer sheets, the held-out project's tasks) is frozen once a batch starts. Everything else may change. |
| Publication | Test material and held-out sets never go on the documentation site (0006). |
| Batch plans | Before each batch, its plan (tasks, configurations, power analysis, decision rule) is committed, tagged and pushed. |
| Model timeline | One table of frontier model releases (date, vendor, model, source) in `1-state-of-the-art/models.md`, updated at each release. It replaces the list in [A5](1-state-of-the-art/a5-model-adaptation.md) finding 6. |
| Milestone tags | A dated tag at each milestone, such as `framing-<date>` and `sota-<date>`, like `v0-design-2026-10-03`. |
| Challenge runs | A new frontier model from Anthropic, OpenAI or a low-cost model vendor triggers a challenge run on the latest tag. Reports go to `reviews/<date>/<cli>-<model ID>/` and record the commit and harness version reviewed. New points are sorted into decisions. |
| Reframing record | At the end of the reframing, an ADR records D1 to D7, and `REFRAMING.md` is deleted. |

## D7: challenge points

| Point | Severity | Challenge | Fix | Lands in |
|---|---|---|---|---|
| [00#5](reviews/2026-11-06/claude-fable/00-root.md) | major | The capture-bench rule promises more than the bench delivers: hooks, MCP servers and scripts run code that a mock model never triggers. | Third-party tools rule: read the source first, then record what they load. | AGENTS.md |
| [00#13](reviews/2026-11-06/claude-fable/00-root.md) | minor | The layout omits files and folders; `notes/<date>/` lacks its prefix. | Partly fixed by the clean-up; the rewritten layout adds `1-state-of-the-art/notes/<date>/` and `CLAUDE.md`. | AGENTS.md |
| [00#14](reviews/2026-11-06/claude-fable/00-root.md) | minor | "Any change is allowed" conflicts with frozen test material and with snapshots. | Snapshots rule. | AGENTS.md |
| [02#15](reviews/2026-11-06/claude-fable/02-methodology.md) | minor | The methodology's verification rule is looser than AGENTS.md's; A7 cites a source that was not re-read. | Sources rule; the A7 citation is fixed in the rerun. | AGENTS.md, rerun |
| [22#2](reviews/2026-11-06/claude-fable/22-decisions.md) | major | No ADR weighs alternatives. | ADR format with "Alternatives considered". | AGENTS.md |
| [22#3](reviews/2026-11-06/claude-fable/22-decisions.md) | major | A git timestamp in a private repository does not prove a preregistration. | Batch plans tagged and pushed before the first run: proof for the team, not for outside reviewers. A public registration for the paper is decided when the paper starts. | AGENTS.md |
| [22#7](reviews/2026-11-06/claude-fable/22-decisions.md) | major | A canary string only guards against public training data, and the site could publish test material. | Publication rule. | Decision 0006 |
| [22#12](reviews/2026-11-06/claude-fable/22-decisions.md) | minor | Claude Code reads AGENTS.md natively; a CLAUDE.md that does not import it hides it. | Checked in the rerun (RQ3); the repository keeps `CLAUDE.md` = `@AGENTS.md` meanwhile. | Rerun |
| [22#15](reviews/2026-11-06/claude-fable/22-decisions.md) | minor | Docusaurus parses MDX: comments, angle brackets and braces in the Markdown can break the site. | Checked when the site is built (0006). | Later |

## Topics for the state-of-the-art rerun

- Memory designs of ChatGPT, the Claude apps and Codex. [A2](1-state-of-the-art/a2-evolving-context.md) finding 9 covers Claude Code's auto memory, Letta, Basic Memory and Beads only.
- Per harness: how to switch off native automatic memory, whether a hook can change a running session's model, and how to block updates during a batch.
- Candidates for the third harness: OpenCode, Hermes (absent from the state of the art), DeepSeek Harness. Whether the chat apps can be run by script.
- Chinese frontier models (DeepSeek, Qwen, Kimi, GLM, MiniMax): current versions, prices, API terms, regions where data is processed.
- Testbed pieces: public projects whose history (issues, discussions, documentation, commits) can be replayed in order, with tests; benchmarks for changing requirements and conflicting timelines ([A2](1-state-of-the-art/a2-evolving-context.md) finding 14); simulated users.
- What an overlay memory must do to replace native automatic memory on each harness: capture during a session, recall, correction, forgetting.
- Owner's hypothesis (2026-11-10): skills give a lift only when tasks are highly similar.
- Multi-model orchestration: routing per subtask, evaluated against single-model references and fixed routing, on a cost–quality plane.
- Prompt optimization against a grader (DSPy, GEPA): results beyond the GEPA project's own ([A5](1-state-of-the-art/a5-model-adaptation.md) finding 15).
- External skills: how each harness installs and updates them (plugin marketplaces, automatic updates, version pinning). Rankings such as [skillleaderboard.com](https://www.skillleaderboard.com/methodology) order GitHub repositories by stars, with no evaluation (checked 2026-11-10).

## Parked

- Guides (act before the agent) and sensors (check after it): words to classify overlay components, not needed now.
