# Methodology

Updated: 2026-11-16 · Version: 2.1 ([decision 0008](../decisions/0008-reframing.md), [decision 0009](../decisions/0009-critique-triage.md))

## Phases

| Phase | Deliverable | Exit criterion |
|---|---|---|
| 1. State of the art | One synthesis per research question, tool catalog, source registry, model timeline; the hypotheses close it | Each question has dated findings and open questions; each hypothesis can be tested with the [measurement](#measurement) below |
| 2. POC | Overlay components, built and measured one at a time | Each core question has a measured comparison on the main testbed, with intervals |
| 3. Paper | Paper | Every result can be replayed from the recorded configurations, versions and tasks |

## Sources and evidence level

| Level | Type |
|---|---|
| A | Peer-reviewed publication |
| B | Preprint, public benchmark, open data, independent research |
| C | Official source, not peer-reviewed: vendor documentation or blog (interested party), regulator, foundation, official text |
| D | Community, press, experience report |

A workshop paper is level B. The registry records the version read and the authors' ties to a vendor whose product the source assesses; an organisation counts once in the totals by level.

A source is cited only after it has been read. A registry entry that was not re-read says so and cannot carry a finding on its own. A finding that rests only on C or D sources is flagged as such.

## Harnesses and models

| Item | Rule |
|---|---|
| Harnesses | Claude Code, Codex, and a third harness for low-cost models: DeepSeek and the other Chinese frontier models (Qwen, Kimi, GLM, MiniMax). A test chooses the third harness among OpenCode, Hermes and DeepSeek Harness: does it load the overlay (instructions, skills, memory) as the other two do? |
| Vendor rule | A vendor's harness runs only that vendor's models: Claude Code runs Claude, Codex runs OpenAI models, DeepSeek Harness runs DeepSeek. A vendor-neutral harness (OpenCode, Hermes) runs any model through its API. An orchestrator that mixes vendors in one run sends each subtask to the matching harness. |
| Access | Claude Code and Codex on the owner's accounts. The third harness on API keys, with a spending limit set after a pilot: pilot cost per session × planned sessions, with a margin. Anthropic forbids third-party tools on the Claude subscription ([A3](../1-state-of-the-art/a3-agnosticism.md) finding 6). |
| Versions | Each run records the harness version and the model IDs the harness reports, not aliases. A batch runs on one installed version, reinstalled for replays. *How to block automatic updates is to verify per harness.* |
| Isolation | Each run starts without user-level overlay, in a disposable working copy, with an explicit permission mode and never a bypass mode. Claude Code: `--safe-mode`, `--restricted`, `dontAsk` with an allow list. Codex: `--ignore-user-config`, `--ephemeral`, a sandbox mode other than full access. |
| Machine | Any operating system. Scripts are in Python and tested on each system used. A script copies the skills into each harness's folder and checks the copies against the source. |
| Chat apps | The ChatGPT and Claude apps are harnesses. They are in scope for RQ1, as places where user memory lives. *Whether they can be run by script, and so measured, is to verify.* |

## Configurations

The unit compared is a configuration: a harness, an overlay (possibly empty) and the models it may call. Configurations are added in stages, references first.

| Configuration | Purpose |
|---|---|
| Bare harness, one model, at several capability levels | References |
| Bare harness with a short hand-written `AGENTS.md`, one model | Ordinary practice: the reference an overlay has to beat |
| Overlay, one model | What the overlay changes |
| Overlay with orchestrator and judge, several models per run | Whether routing per subtask beats the references |
| Orchestrator with fixed routing: always the small model, always the frontier model | Baselines for the judge |
| Overlay with prompts optimized against a grader | What prompt optimization changes (optional) |

The same model runs on two harnesses only when results differ between harnesses and need explaining. The comparison then includes how well the model fits each harness.

## Testbed and data

| Source | Use | Data rule |
|---|---|---|
| This repository and the owner's own preferences | First runs of each overlay component, as soon as it is built. A real multi-session project, without client data. | The owner's own data: any account and provider. |
| Replays of public project histories: issues, discussions, documentation and commits, in their original order | Main evidence. A multi-session project whose tasks tests can check, and whose documents change and contradict each other. History taken after the models' training cutoff, to limit contamination. One project is held out for evaluation only. | Public: any account and provider, licenses respected. |
| Public benchmarks | Single-model references; the difficulty range for the judge; pieces of RQ1 such as changing requirements, conflicting timelines, a policy that outranks the user ([A2](../1-state-of-the-art/a2-evolving-context.md) finding 14). | Public: licenses respected. |
| A scripted user | Answers the agent's questions from a hidden answer sheet, so that questions to the user and human interventions can be measured. Some tasks hold missing or contradictory information that only the user can settle. Calibrated on a few runs where the owner answers in its place. | — |
| Real client projects | Later, to check that results hold on real projects. | Never in the repository. Only on business accounts whose terms exclude training on the data, with the client's agreement, and on providers and processing regions the agency's policy allows. |

## Measurement

| Item | Rule |
|---|---|
| Results | Per task and configuration: success within the task budget; tokens by type (input, cached, output); time per session, waits for limit windows excluded; human interventions, counted as questions answered by the scripted user and permission requests escalated to it; instructions repeated or corrected per session. Per episode: whether the whole replayed history is completed. On the repository testbed: the owner's minutes of set-up, upkeep and review. |
| Task budget | Time and tokens per task, set before each batch. A task unfinished within the budget is a failure. |
| Comparison | Configurations run on the same episodes. Tasks of one episode share artifacts and memory, so the unit is the episode: paired differences per result, with confidence intervals from a bootstrap over episodes. The difference between two named configurations on one result is a lift. Each configuration is a point on a cost–quality plane. |
| References | Per harness: the bare harness with one model, at several capability levels, and the same with a short hand-written `AGENTS.md`. Each run records the context the harness sends, which shows whether the run was bare. |
| Sample size | Before each batch, a power analysis sets the number of episodes and trials, from the smallest difference worth detecting and the variance measured in the pilot. That difference is also the margin δ of the decision rule, per result. |
| Grading | Automatic checks first: tests, exact answers. Passing tests and acceptance are reported apart: the grader below also judges a sample of runs that pass, as a reviewer would before merging. Otherwise a grader from a model family not under test, blind to the configuration, with answer order randomized, checked against human grades on a sample. |
| Components | Added one at a time, in build order. Each addition is measured against the configuration without it, so a component's effect is stated given the components already present. Interactions are tested only for pairs that matter, such as memory and judge. |
| Decision rule | Cost has two parts: money, and human minutes including the set-up and upkeep of the overlay. A component stays when quality improves, or when quality stays within δ while one cost part falls and the other stays within its δ, each interval excluding the boundary. It is negligible when the whole interval lies within ±δ, and otherwise reads "no evidence". A trade between money and minutes goes to the owner, and the decision is recorded. |
| Judge | Its decisions are scored against labelled examples held out from its calibration. The minimum number of examples per decision type is set before calibration. |
| Cost | Money is computed afterwards from one dated price table. The cached share is reported per harness, not compared across harnesses: each harness manages its own cache. |
| Native memory | Off in every run, except in a configuration that measures it. The memory folder is checked empty after each run. |
| Security | Checked, not measured: a fixed set of injections runs as a smoke test on every component that reads untrusted content (external skills, imported memory, project documents). No attack success rate is claimed. |
| Durability | The same configurations are replayed on each new frontier model, dated by the model timeline. |
| Scope of results | Results depend on the model. Whether they also depend on task difficulty is a hypothesis of the state of the art. |

## Principles

- Every finding and decision is dated. Frontier model releases are dated in the model timeline, and each one triggers a challenge run of the repository ([AGENTS.md](../AGENTS.md)).
- Each artifact is tested as soon as it is built ([decision 0007](../decisions/0007-reframing-and-clean-up.md)).
- No client data enters the repository.
- The repository is its own first testbed.
