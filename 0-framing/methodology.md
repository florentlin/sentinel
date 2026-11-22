# Methodology

Framing version 2.1, measurement amended 2026-11-22 ([decision 0008](../decisions/0008-reframing.md), [decision 0009](../decisions/0009-critique-triage.md))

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

The [portability review](../1-state-of-the-art/rq3-portability.md) covers third-harness selection and version pinning. The [model timeline](../1-state-of-the-art/models.md) records hosted options, Inkling 2 Mini with Hermes Agent and the checks needed to admit the local configuration.

| Item | Rule |
|---|---|
| Harnesses | Claude Code, Codex, and a third harness for low-cost models: DeepSeek and the other Chinese frontier models (Qwen, Kimi, GLM, MiniMax). A test chooses the third harness among OpenCode, Hermes and DeepSeek Harness: does it load the overlay (instructions, skills, memory) as the other two do? |
| Vendor rule | A vendor's harness runs only that vendor's models: Claude Code runs Claude, Codex runs OpenAI models, DeepSeek Harness runs DeepSeek. A vendor-neutral harness (OpenCode, Hermes) runs any model through its API. An orchestrator that mixes vendors in one run sends each subtask to the matching harness. |
| Access | Claude Code and Codex on the owner's accounts. The third harness on API keys, with a spending limit set after a pilot: pilot cost per session × planned sessions, with a margin. Use the documented account and access method for the selected harness. For local inference, record any separately metered auxiliary calls. |
| Versions | Pin and record the executable, provider, model or weight revision, profile and extension versions. Apply the [per-host update controls](../1-state-of-the-art/rq3-portability.md#holding-a-batch-configuration-still) and verify versions before each episode. When a hosted alias hides its backing revision, report that limitation. |
| Isolation | Each run starts without user-level overlay, in a disposable working copy, with an explicit permission mode and never a bypass mode. Use isolated user configuration, restricted tool permissions and an explicit allow list. For Claude Code, reserve instruction-suppressing flags such as `--safe-mode` for an arm intended to omit those inputs. For Codex, verify the selected sandbox and the separate read/write memory controls. Capture the instructions and allowed operations actually present in every ordinary-reference and overlay arm. |
| Machine | Any operating system. Scripts are in Python and tested on each system used. A script copies the skills into each harness's folder and checks the copies against the source. |
| Chat apps | The ChatGPT and Claude apps are harnesses. They are in scope for RQ1, as places where user memory lives. Admit a scripted app condition only after verifying that it reads and writes the intended account or project memory. Use the [documented entry points](../1-state-of-the-art/rq3-portability.md#chat-apps-and-account-memory) to distinguish an app session from an API conversation. |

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
| Public benchmarks | Single-model references; the difficulty range for the judge; [targeted RQ1 probes](../1-state-of-the-art/rq1-memory.md#benchmarks-for-the-poc) for graded repository work, changing requirements, and memory governance. | Public: licenses respected. |
| A scripted user | Answers the agent's questions from a hidden answer sheet, so that questions to the user and human interventions can be measured. Some tasks hold missing or contradictory information that only the user can settle. Calibrated on a few runs where the owner answers in its place. | — |
| Real client projects | Later, to check that results hold on real projects. | Never in the repository. Only on business accounts whose terms exclude training on the data, with the client's agreement, and on providers and processing regions the agency's policy allows. |

## Measurement

The primary comparison follows configurations to their normal stopping point on routine short tasks and longer project episodes. Establish the short-task group from timed practitioner pilots before evaluating the models. [Decision 0011](../decisions/0011-capability-and-completion-time.md)

| Item | Rule |
|---|---|
| Results | For all assigned tasks, report the fraction with an accepted delivery by each prespecified elapsed time. Start the clock at submission and include startup, retries, tool calls and user-visible waits. Report rate-limit waits, grading time, tokens by type, questions, permission escalations, repeated or corrected instructions and active owner minutes separately. Record setup, upkeep and review, and completion of the whole episode. |
| Stopping | Record accepted deliveries, runs that ended without one, and operational interruptions with their reasons and costs. Preregister operational stops and record native limits. Label the observed curve as delivery under the recorded stop policy. For uninterrupted capability at time t, report a lower bound from known accepted deliveries and an upper bound adding runs interrupted by t whose acceptance by t is unknown. A ranking can remain unresolved. Use a common ceiling when measuring efficiency or a real deadline. |
| Comparison | Configurations run on the same episodes. Tasks of one episode share artifacts and memory, so the unit is the episode: paired differences per result, with confidence intervals from a bootstrap over episodes. The difference between two named configurations on one result is a lift. Each configuration is a point on a cost–quality plane. |
| References | Per harness: the bare harness with one model, at several capability levels, and the same with a short hand-written `AGENTS.md`. Each run records the context the harness sends, which shows whether the run was bare. |
| Sample size | Before each batch, a power analysis sets the number of episodes and trials, from the smallest difference worth detecting and the variance measured in the pilot. That difference is also the margin δ of the decision rule, per result. |
| Grading | Report automatic test results and blind acceptance separately. Review every delivered pilot artifact. If multiple submitted revisions can qualify, draw a probability sample of task-runs with positive inclusion probabilities for test-passing and test-failing deliveries. Blind-grade all eligible submissions in each selected run and use its earliest acceptable delivery time. Weight task-runs for inclusion and account for grading-sample and episode uncertainty. All assigned tasks stay in the denominator. Use human grades to check any model grader, choose a grader family outside the comparison, and randomize answer order. |
| Components | Added one at a time, in build order. Each addition is measured against the configuration without it, so a component's effect is stated given the components already present. Interactions are tested only for pairs that matter, such as memory and judge. |
| Decision rule | Cost has two parts: money, and human minutes including the set-up and upkeep of the overlay. A component stays when quality improves, or when quality stays within δ while one cost part falls and the other stays within its δ, each interval excluding the boundary. It is negligible when the whole interval lies within ±δ, and otherwise reads "no evidence". Record the owner’s decision on trade-offs between money and owner minutes. Present a material increase in elapsed time alongside the rule’s result. |
| Judge | Its decisions are scored against labelled examples held out from its calibration. Set the minimum number of examples per decision type before calibration. Compare the runtime judge with the fixed policy on the same trigger and use an independent grader for the delivered artifact. See [RQ2](../1-state-of-the-art/rq2-judge.md). |
| Cost | Money is computed afterwards from one dated price table. The cached share is reported per harness, not compared across harnesses: each harness manages its own cache. |
| Native memory | Off in every run, except in a configuration that measures it. Where a local memory store is exposed, check it after each run. See the [RQ1 preflight proposal](../1-state-of-the-art/rq1-memory.md#native-memory-and-overlay-replacement) for checking reads, delayed writes and hosted surfaces. |
| Security | Checked, not measured: a fixed set of injections runs as a smoke test on every component that reads untrusted content (external skills, imported memory, project documents). No attack success rate is claimed. Include delegation boundaries. [Security constraints](../1-state-of-the-art/security.md) |
| Durability | The same configurations are replayed on each new frontier model, dated by the model timeline. |
| Scope of results | Results depend on the model. Whether they also depend on task difficulty is a hypothesis of the state of the art. |

## Principles

- Every finding and decision is dated. Frontier model releases are dated in the model timeline, and each one triggers a challenge run of the repository ([AGENTS.md](../AGENTS.md)).
- Each artifact is tested as soon as it is built ([decision 0007](../decisions/0007-reframing-and-clean-up.md)).
- No client data enters the repository.
- The repository is its own first testbed.
