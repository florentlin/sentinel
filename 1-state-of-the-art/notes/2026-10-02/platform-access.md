# Running the POC on subscriptions and on DeepSeek (2026-10-02)

*Read on 2026-10-02, after the owner chose Claude Code and Codex on subscriptions, and OpenCode with a low-cost model.*

| Key | URL read | Finding |
|---|---|---|
| claudecode-headless | [code.claude.com/docs/en/headless](https://code.claude.com/docs/en/headless) | "With `--output-format json`, the response payload includes `total_cost_usd` and a per-model cost breakdown … Both figures are client-side estimates and can differ from your actual bill." The JSON also carries usage metadata. |
| claudecode-headless | [code.claude.com/docs/en/authentication](https://code.claude.com/docs/en/authentication) | `claude setup-token` generates a one-year OAuth token, set as `CLAUDE_CODE_OAUTH_TOKEN`: "Use this for CI pipelines and scripts where browser login isn't available." Requires a Claude subscription. Bare mode (`--bare`) does not read it. |
| claudecode-legal | [code.claude.com/docs/en/legal-and-compliance](https://code.claude.com/docs/en/legal-and-compliance) | "Advertised usage limits for Pro and Max plans assume ordinary, individual usage of Claude Code and the Agent SDK." OAuth is "designed to support ordinary use of Claude Code and other native Anthropic applications"; an end user may sign in to "the unmodified Claude Code binary with their own Claude subscription". |
| (costs page) | [code.claude.com/docs/en/costs](https://code.claude.com/docs/en/costs) | Session and weekly limits on subscription plans; on Team and Enterprise, per-seat allowances reset "on a rolling five-hour window and a weekly window". |
| codex-noninteractive | [learn.chatgpt.com/docs/non-interactive-mode](https://learn.chatgpt.com/docs/non-interactive-mode) | `codex exec --json` emits JSONL events; `turn.completed` carries `usage` with `input_tokens`, `cached_input_tokens`, `output_tokens`, `reasoning_output_tokens`. ChatGPT-managed auth in CI is an advanced path: seed `~/.codex/auth.json` on trusted runners; "Do not use this workflow for public or open-source repositories." |
| codex-noninteractive | [learn.chatgpt.com/docs/auth](https://learn.chatgpt.com/docs/auth) | "Use API key authentication for programmatic Codex CLI workflows, such as CI/CD jobs." With an API key, "Codex uses standard API pricing instead of included ChatGPT plan credits." |
| deepseek-docs | [api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing) | Models `deepseek-flash` (DeepSeek-V4.1-Flash) and `deepseek-v4-pro`; 1M context; OpenAI-format, Anthropic-format (`/anthropic`) and Responses API. Per million tokens, off-peak / peak: Flash $0.003 / $0.006 cache hit, $0.15 / $0.30 cache miss, $0.60 / $1.20 output; V4 Pro $0.022 / $0.044, $0.66 / $1.32, $1.98 / $3.96. Peak: 01:00–04:00 and 06:00–10:00 UTC, Monday to Friday. Vendor prices, subject to change. |
| deepseek-docs | [agent integrations](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code) | Claude Code: `ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic`, `ANTHROPIC_AUTH_TOKEN`, model `deepseek-flash[1m]`. Codex: a `[model_providers.deepseek]` section and a `models.json`, through the Responses API. OpenCode (≥ 1.18.30): built-in provider (`/connect`, then `deepseek`). |

## For the POC

- Token counts stay available on subscriptions; the cost reported for Claude Code is an estimate at API prices, usable as a normalized cost.
- Plan limits pace the runs: measure the real consumption on a pilot before scheduling a full batch.
- DeepSeek on the three CLIs allows the same model on every harness: the harness's effect can be separated from the model's (E3, RQ7). With a non-Anthropic `ANTHROPIC_BASE_URL`, Claude Code turns tool search off (see the [hooks note](hooks-and-shared-skills.md)): a harness difference to record.
