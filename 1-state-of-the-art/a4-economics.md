# A4 — Economics

> **RQ4** — Which levers reduce tokens, cost and time at equal quality?
>
> Reviewed: 2026-10-02 · Notes: [a4-a5](notes/2026-09-23/a4-a5-tokens-models-routing.md), [a2a §Q2](notes/2026-09-23/a2a-context-memory.md), [verification](notes/2026-09-24/check-a4-a5-economics-models.md)

Almost all quantified measurements come from vendors, on their own products (level C). The few independent data points are flagged.

## Findings

1. **The relevant unit is the cost per successful task** (and its tail, p90), not the price per token.
   - The number of steps dominates. On SWE-bench Verified (2026-02), Haiku 4.5 is 5 times cheaper per token than Opus 4.6, but makes more than twice as many calls: it is only 1.7 times cheaper per task, for 9 points less success.
   - Tokenizers differ: Claude 4.7 and later count about 30% more tokens for the same text (vendor figure).
   - Out of 20 problems, 2 accounted for 43% of the spend.

   [swebench-leaderboard — B; anthropic-cost-doc, anthropic-pricing — C]
2. **The prompt cache is the only lever that is robust everywhere.** It makes agent loops 2.7 to 5.3 times cheaper (vendor figure). Reads: 10% of the input price at Anthropic (5% on Opus 5.5, 2.5% on Fable 5.1) and at OpenAI since GPT-5.6. Writes: 1.25 times that price. Condition: stable prefix, append-only history, fixed tool list, same model throughout the session. Clearing tool results invalidates the cache. So does changing the effort, except on recent models from both vendors (beta at Anthropic). [anthropic-cost-doc, anthropic-caching-doc, anthropic-cache-diagnostics, openai-caching-doc, openai-gpt6-guide, manus-2025-context — C]
3. **Several levers deliver far less than announced, including at the same vendor.**

   | Lever | Announced | Measured later |
   |---|---|---|
   | Context clearing (context editing) | −84% tokens (2025) | +74% cost on short sessions, no gain on long ones (2026) |
   | Tool search | −85% tokens | −45% cost with 502 tools, −20% with the GitHub MCP server; accuracy unchanged |
   | Programmatic tool calling | −37% tokens | −38% input tokens with 75 tools, but +8% cost on τ²-bench |
   | Code execution via MCP | −98.7% (illustrative scenario) | Without MCP, on a data file: −92% cost, 25/25 successes versus 6/25 |
   | Masking of old tool outputs | — | Cost halved versus the raw agent, like an LLM summary; equal or slightly higher success (independent study) |

   [anthropic-2025-contextmgmt, anthropic-cost-doc, anthropic-advanced-tools, anthropic-ptc-doc, anthropic-2025-codeexec-mcp — C; lindenbauer-2025-complexity — A]
4. **Tool definitions are a fixed cost on every request.** 58 MCP tools weigh about 55,000 tokens; the full Cloudflare API as MCP, 1.17 million. Beyond about 10,000 tokens, Anthropic advises on-demand loading. Another route: exposing the API as code. [anthropic-advanced-tools, cloudflare-codemode — C]
5. **Prompt debt has a measurable cost.** On 44 tickets, prompts written for Opus 4.8 cost 36% more on Opus 5, with no gain. After audit: −14% and +5 points of accuracy. Removing the over-followed "verify twice" instruction cut the cost by about a third. [anthropic-cost-doc — C]
6. **Output form matters.** A 5-section memo costs 2.8 times more than a one-line answer, at equal accuracy. [anthropic-cost-doc — C]
7. **Multi-agent is not a cost-saving lever.** It consumes about 15 times more tokens than a chat. A coordinator with cheaper workers was cost-effective only on work exceeding a context window (−47 to −55% cost, but −10 to −12 points) and on the cost tail of routine tasks. Elsewhere, the same model alone, at lower effort, cost less. Recent Claude models delegate too much; GPT-6 Astra not enough, according to OpenAI. [anthropic-2025-multiagent, anthropic-cost-doc, anthropic-prompting-doc, openai-gpt6-guide — C]
8. **Batch processing: −50%** at Anthropic and OpenAI, for tasks that can wait up to 24 h. [anthropic-pricing, openai-pricing — C]

9. **Subscriptions can drive scripted runs, within plan limits.** Claude Code accepts a long-lived subscription token for scripts and CI; Codex accepts account credentials on trusted runners, API keys remaining its default for automation. Both report tokens in their JSON output (Claude Code adds an estimated cost, not a bill). Anthropic states that its advertised plan limits assume ordinary, individual usage. [claudecode-headless, claudecode-legal, codex-noninteractive — C]
10. **Open models cost about 10 to 30 times less per token.** DeepSeek V4.1 Flash: $0.15 to $0.30 per million input tokens without cache, $0.003 to $0.006 with, $0.60 to $1.20 per million output tokens, off-peak hours at half price (2026-10-02); against $4 and $20 for Opus 5.5 ([A5](a5-model-adaptation.md)). [deepseek-docs, anthropic-pricing — C, vendor prices]

## Order of application

Validate each lever in isolation against an evaluation. Anthropic recommends about 50 cases and at least 5 trials per configuration before going to production. [anthropic-cost-cookbook — C]

1. Architecture designed for the cache.
2. Anti-overload audit of prompts, skills and `AGENTS.md`: remove MUST and CRITICAL, imposed preambles, contradictions ([A5](a5-model-adaptation.md)).
3. Effort setting per task type, with escalation on verifiable failure.
4. MCP tooling: on-demand loading, code execution for large APIs.
5. Lightweight decision layer for micro-decisions ([A5](a5-model-adaptation.md)).

## For the POC

- **Instrumentation:** log usage per request (uncached input, cache reads and writes, output including reasoning), then aggregate per task.
- **Measures:** cost per successful task and p90, cache hit rate, fixed tokens of the connected MCP servers.
- **Open questions:**
  - Do the gains measured by vendors reproduce in third-party tools and on our tasks?
  - Subscription or API for an agency? The question also touches on confidentiality ([A9](a9-security.md)).
