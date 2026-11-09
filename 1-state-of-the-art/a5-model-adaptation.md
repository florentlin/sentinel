# A5 — Model adaptation

> **RQ5** — How to calibrate the harness and reasoning effort depending on the model and the task?
>
> Reviewed: 2026-10-02 · Notes: [a4-a5](notes/2026-09-23/a4-a5-tokens-models-routing.md), [verification](notes/2026-09-24/check-a4-a5-economics-models.md), [decision points, 2026-10-02](notes/2026-10-02/hooks-and-shared-skills.md)

## Findings

### Reasoning effort

1. **Providers have converged on a discrete effort setting**: OpenAI from `none` to `max` (`max` since GPT-5.6, 2026-07), Anthropic from `low` to `max`, Gemini from `minimal` to `high`, depending on the model. This setting also drives the number of tool calls. Default: `none` (GPT-5.1, 5.2), `medium` (GPT-5, 5.5, 5.6, GPT-6 Sol and Luna, Opus 5.5, Gemini 3.5 to 3.8 Flash), `high` (other Claude models, Gemini 3.1 Pro). Hence a per-model mapping table, to be kept up to date. [anthropic-effort-doc, openai-reasoning-doc, gemini-thinking-doc — C]
2. **The effect of effort depends on the task.**
   - In document research, `medium` matches `high` at 70 to 87% of the cost.
   - In long coding tasks, lowering effort costs 2 to 8 points.
   - On SWE-bench (independent measurement), GPT-5.2 gains 2.8 points from `none` (default) to `high`, at 1.9 times the cost.
   - With a verifier (tests), low effort then rerunning failures at `high`: 97% versus 95.3% all at `high`, for about 40% less cost (vendor measurement).

   [anthropic-cost-doc — C; swebench-leaderboard — B]
3. **Thinking longer can degrade the result**: distraction, overfitting to the problem framing, spurious correlations. [gema-2025-inverse, sui-2025-overthinking — A]

### Prompt overload

4. **Vendor guides converge: legacy scaffolding hurts recent models.**
   - OpenAI (GPT-5): contradictory or vague instructions make the model spend reasoning on reconciling them.
   - OpenAI (Codex): imposing an upfront plan, preambles or status updates can stop it before it finishes.
   - OpenAI (GPT-6, 2026-09): Astra may be more sensitive to skills and `AGENTS.md`, to be audited.
   - Anthropic: "CRITICAL: You MUST" makes tools over-trigger; for Fable 5, legacy skills are often too prescriptive.
   - Measured cost: +36% per task with prompts from the previous model ([A4](a4-economics.md)).

   [openai-gpt5-guides, openai-codex-guide, openai-gpt6-guide, anthropic-prompting-doc, anthropic-prompting-fable5, anthropic-cost-doc — C]
5. **This mechanism explains the case observed with GPT-5.6 Sol and OmO**: about 4 h of thinking with this overlay designed for weaker models, versus under an hour with a single prompt, for the same result. Hypothesis consistent with the guides, not measured ([A6](a6-durability.md)).

### Model landscape (2026-09)

6. **The landscape is very recent**: Fable 5.1 (2026-09-01), GPT-6 Astra (2026-09-03), Opus 5.5, GPT-6 Sol and Luna (2026-09-22). Mid-range prices are falling, per million tokens: $4/$20 for Opus 5.5, $2/$10 for Sonnet 5 and GPT-6 Sol (up to 272K input tokens). Haiku 4.5 will be retired 2026-10-15 at the earliest, but with no notice as of 2026-09-24, although Anthropic promises at least 60 days' notice. [anthropic-models-doc, anthropic-pricing, openai-changelog, openai-pricing — C]
7. **Only one independent comparison covers the September 2026 models.** As of 2026-09-24, the Artificial Analysis index (v4.3.2) ranks, at `max`, Opus 5.5 (58) ahead of Fable 5.1 and GPT-6 Astra (53), then GPT-6 Sol (48). SWE-bench stops at 2026-02-26, METR at 2026-05-08, and HAL is no longer updated. Vendors cite different versions of Terminal-Bench. [swebench-leaderboard, metr-public, metr-time-horizons, hal, artificialanalysis — B; anthropic-cost-doc — C]
8. **Open models track the frontier within a few points, at 10 to 46 times lower cost.** In 2026-02, on SWE-bench with the same harness, MiniMax M2.5 solved 75.8% of tasks versus 76.8% for Opus 4.5, at a tenth of the cost. In 2026-09, on the Artificial Analysis index, the best open model is 5 points behind Opus 5.5 by default and 12 behind its `max`, at $0.13 per task versus $1.34 and $5.98. They remain an option for subtasks, if the hosting is suitable for client data. [swebench-leaderboard, artificialanalysis — B]

### Routing

9. **Router promises date from 2024.** RouteLLM (ICLR 2025) costs up to 3.66 times less than GPT-4 alone for 95% of its quality on MT Bench, 1.4 to 1.5 times on MMLU and GSM8K, with 2024 models. No replication found on 2026 models. In an agent loop, switching models on every request loses the cache, which is specific to each model. [ong-2024-routellm — A; anthropic-cache-diagnostics — C]
10. **Best-supported forms of routing:**
    - choose the model once per task or per session;
    - escalate the same model's effort after a verifiable failure;
    - delegate isolated subtasks to cheaper subagents;
    - consult a more capable advisor (advisor tool), useful depending on how often it is consulted, less so when the executor is close to the frontier.

    [anthropic-advisor-doc, anthropic-cost-doc — C]

### Decision models: Jev and alternatives

11. **Jev (TypeSafe AI, 2026-09-15) is a hosted zero-shot classifier**, a description its CEO accepts. It returns probabilities (yes/no, choice, score), no text. Cost: $0.042 per million input tokens, free output. Latency: 70 to 500 ms according to the vendor, measured medians of 0.24 to 0.9 s. Published limits: text only, 64K tokens per request, English first, US hosting. [typesafe-docs, typesafe-2026-launch, typesafe-sdk — C; hn-2026-jev, jev-phishing-bench, jev-eval — D]
12. **110 community evaluations (as of 2026-09-23) converge on the shape of the task.** Mostly individual tests with small budgets.
    - Strong on short inputs with clear labels, weak on long or fuzzy ones: 62.6% versus 81.3% for Haiku 4.5 on phishing.
    - Probabilities reliable only at the extremes, to be recalibrated per task: isotonic regression brings the calibration error from 0.117 to 0.008, with no accuracy gain.
    - Injection: one line stating a false fact brings a task from 96.5% down to 26.5%. A direct order almost always fails: 1 flip out of 1,056, versus 3 to 63% for other decision models.
    - The figures "193.6× faster, 444.6× cheaper" come from four internal workflows against GPT-6 Astra and Fable 5.1, the high end of the range according to the vendor. Measured against small models: 5 to 56 times cheaper, 1.7 to 6 times faster.

    [jev-phishing-bench, jev-eval, awesome-jev-robustness, ayautomate-jev — D; typesafe-2026-launch — C]
13. **Open alternatives already exist.** Laya, kev and Nimble expose the same `POST /v1/systemone` API; SemIf and poorjev reuse the pattern with their own interface. Classic options: lightweight classifiers (SetFit, GLiClass), constrained decoding (XGrammar, Outlines), small local models. Running them locally keeps client data at the agency. [laya, kev, nimble, semif, poorjev, setfit, gliclass, xgrammar, outlines — D]
14. **The right use is an extremes filter, with escalation.** Reject below a learned threshold, act directly above about 0.9, hand intermediate cases to a capable model: a fallback to GPT-5.6 Terra delivers its accuracy at 26 to 28% of its cost. On phishing, a decomposition into five narrow questions, followed by a regression, brings Jev from 62.6% to 95% and Haiku 4.5 to 93.2% (difference not significant); a regex reaches 91.8%. Question design therefore matters more than the engine. Never make it the only security safeguard. [jev-eval, jev-phishing-bench, ayautomate-jev — D]

### Adapting prompts to each model

15. **Two approaches exist.** OmO writes its prompts by hand, per model family. DSPy and GEPA (ICLR 2026) automatically optimize prompts or skills per model against an evaluator. Only the GEPA project has documented a transfer between models, not replicated: skills learned with gpt-5-mini improve Claude Code with Haiku 4.5, on two repositories. [omo, dspy — D; gepa — A; gepa-2026-skills — C]

### Decision points in the tools

16. **The tools expose decision points unevenly.** Claude Code has 33 hook events: a hook can answer the agent's question to the user (AskUserQuestion) and allow or deny a permission request. Its hooks evaluated by a small model can only block, not answer or add context: a routing model must sit behind a command, HTTP or MCP-tool hook. Codex has 12 events and only command and MCP-tool handlers; its hooks decide permissions but cannot answer the agent's questions, and approvals can go to a built-in reviewer agent. OpenCode uses JavaScript plugins and takes answers through its HTTP API. Claude Code and Codex share the hook payload vocabulary, so one decision service exposed as an MCP tool can serve both. [claudecode-hooks, codex-docs, codex-auto-review, opencode-docs, opencode-source — C]
17. **Vendors are testing pre-selection of skills and tools.** Claude Code drops skill descriptions beyond 1% of the context window, Codex beyond 2%; OpenCode lists every skill. Claude Code, Codex and the Anthropic API defer tool definitions behind a search; the API accepts a custom search. Codex runs six cheap skill selectors on every turn in shadow mode, to measure them (source code, no published results). [claudecode-skills, codex-docs, codex-source, anthropic-tool-search-doc — C]

## For the POC

- **Sweep effort by agency task type**, and start over with each new model.
- **"Anti-overload" treatment**: audit prompts, skills and `AGENTS.md`, then measure cost and quality before and after.
- **Decision layer:** compare, with an identical API, Jev, a local alternative (Laya or kev) and a small model (same decomposition into questions, same calibration). Learn two thresholds per question and always provide a "none / unknown" option. First use case: classifying assertions in the integration protocol ([model v0](../archive/2-poc/model-v0.md)); then the hook points of H4 (task start, question to the user, permission request), served as an MCP tool to Claude Code and Codex.
- **Open questions:**
  - What share of agency tasks is automatically verifiable, a condition for effort escalation?
  - Do calibrated thresholds survive silent model updates?
