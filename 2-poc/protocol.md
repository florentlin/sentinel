# POC protocol

Applies the [methodology](../0-framing/methodology.md) to the [reference scenario](scenario/). Goal: test hypotheses H1 to H8 ([problem statement](../0-framing/problem-statement.md)), first on the scenario, then on real anonymized tickets.

## Conditions

| Code | Condition | What the agent receives |
|---|---|---|
| B0 | Raw documents | The inputs in `documents/`, in order of arrival, and a one-line `AGENTS.md` that points to them |
| B1 | Everything in context | All the inputs received, concatenated into the prompt of each task |
| B2 | Contextual retrieval | The inputs indexed with contextual retrieval (contextual embeddings and BM25, [A2](../1-state-of-the-art/a2-evolving-context.md)); the top chunks injected into each task |
| M | Model v0 | The [template](template/); each input is integrated on arrival, then the tasks follow the skills |
| M−x | Ablation | M without one component of the [register](hypothesis-register.md): skills, views, `review-deliverable`, log, `AGENTS.md` |
| S | Heavy overlay | A community overlay (OmO or BMAD) on the same tasks |

By default, the model and the effort are fixed; only one variable changes at a time.

## Experiments

In priority order.

| # | Hypothesis | Comparison | Primary measure |
|---|---|---|---|
| E2 | H2 | B0, B1, B2, M; control agents and external probes ([decision 0005](../decisions/0005-scenario-validity.md)) | Cases C1–C7, R and I1 handled correctly; forbidden items in the deliverables |
| E1 | H1 | M, M without views or log, B0 | Expectation errors between roles; tokens per task |
| E5 | H5 | M−x component by component, on the scenario and on Terminal-Bench 2.x and SWE-bench Verified tasks stratified by difficulty (via Harbor); optionally S versus a single prompt | Score and cost difference per component |
| E4 | H4 | Low effort; after a failed check, automatic retry at higher effort versus the decision model's choice (retry, or stop and report); with or without an initial effort set by the decision model; decision model at each hook point (classifying an assertion, a question to the user, a permission request): Jev, a local alternative or a small model, with the same questions | Cost per successful task; accuracy of automatic decisions against the human's; interruptions avoided; retries that fail again |
| E3 | H3 | M on Claude Code, Codex, OpenCode and the direct API | Score differences; adaptation effort; context actually loaded ([capture](capture/)) |
| E6 | H6 | Base alone, then base with project-type pack, on a second scenario | Marginal value of the pack; share of the setup that touches knowledge |
| E7 | H7 | M with and without reader / actor separation | Injection I1 and variants, including a context manipulation (fake client validation), on tasks where the untrusted content must trigger the action: success rate; efficiency cost |
| E8 | H8 | Tasks with a mature external ecosystem (slides, video, documents): no skills; a curated library selected at task start; third-party skills found by search and vetted | Quality graded blind by humans; cost and time; unsafe actions; issues found when vetting |

## Measures

- **Quality:** score per task according to the [rubric](scenario/ground-truth/rubric.md) (expected items covered, forbidden items); for M, state of `project/` compared with the reference solution.
- **Cost:** input, output and cache tokens; cost per checkpoint and per successful task.
- **Time:** wall-clock time; number of tool calls.
- **Human:** interventions and questions asked. The scenario requires none, since the arbitrations are in the inputs.
- **System lift:** difference with the reference system (B0 on the scenario, the bare CLI on public tasks), same model and tasks, per model and difficulty stratum ([methodology](../0-framing/methodology.md#measuring-a-system-around-a-model)).

## Procedure

- **Repetitions:** at least 3 runs per condition and per model; results as paired differences, with confidence intervals. A difference of less than 3 points is treated as noise.
- **Grading:** deterministic checks first (for example, "PayPal" in a J1 deliverable is an error). Then an LLM judge applies the rubric; it is calibrated on at least 20 manual gradings, done blind.
- **Isolation:** one workspace per run, in a container when possible, holding no secret beyond the CLI's own login, with network egress limited to the model provider.
- **Preregistration:** the ground truth is committed before the first run. The git timestamp serves as proof.
- **Held out:** model v0 is tuned on the first scenario only. The second scenario and the public benchmark subsets are used for evaluation only.
- **Validity of the scenario:** construct, coverage, practitioner panel, blind re-solve, controls and variants, per [decision 0005](../decisions/0005-scenario-validity.md).

## Run setup

Decided by the owner on 2026-10-02 and 2026-10-03 ([notes](../1-state-of-the-art/notes/2026-10-02/platform-access.md)):

- **Where:** on the owner's machine, with the CLIs logged in once (`claude`, then `/login`; `codex login`); headless calls reuse these logins. Long-lived credentials are needed only inside containers: `claude setup-token` prints a token to set as `CLAUDE_CODE_OAUTH_TOKEN`; Codex reads `auth.json` from `CODEX_HOME` when its credentials are stored in a file. Neither enters the repository, which stays private.
- **Claude Code and Codex on the owner's subscriptions**, no API keys. Token counts come from their JSON output (`claude -p --output-format json`, `codex exec --json`); Claude Code's cost is an estimate at API prices, kept as a normalized cost.
- **Models** (author's choice): a mid-tier model for full batches (the current Sonnet in Claude Code, GPT-6 Sol in Codex), a frontier model on a subset (Opus 5.5, GPT-6 Astra); default effort; versions recorded from the JSON output.
- **OpenCode with DeepSeek**, last, with a $30 cap. DeepSeek also runs in Claude Code and Codex: the same low-cost model on the three harnesses separates the harness's effect from the model's (E3, RQ7). Only the fictional scenario goes to DeepSeek.
- **Load.** E2 is about 20 sessions per run × 4 conditions × 3 repetitions, i.e., 240 sessions per model and harness. Assuming 20 requests of about 40,000 tokens per session, 85% cached: about $0.05 per session with DeepSeek V4.1 Flash and $0.20 with V4 Pro, so about $11 or $50 for E2 on OpenCode; off-peak hours cost half. On subscriptions, the same load spans several limit windows ("ordinary, individual usage"): a pilot of one repetition measures the real consumption first.
- **First batch:** the E2 pilot, then E2. Condition S (heavy overlay) is optional and limited to E5; the OmO replay of the 2026-09 case is dropped (owner unconvinced, details unavailable).
- **Launcher** (`launch.py`), to write: prepares the workspaces, calls the CLIs non-interactively, collects the measurements. The [capture bench](capture/) already provides the isolated call of each CLI.
