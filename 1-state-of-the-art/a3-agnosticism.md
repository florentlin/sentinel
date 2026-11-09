# A3 — Agnosticism

> **RQ3** — What base stays portable across Claude Code, Codex, OpenCode and the direct API?
>
> Reviewed: 2026-10-02 · Notes: [a3](notes/2026-09-23/a3-agnosticism.md), [tools §1](notes/2026-09-23/tools-ecosystem.md), [verification](notes/2026-09-24/check-a3-agnosticism.md), [shared skills, 2026-10-02](notes/2026-10-02/hooks-and-shared-skills.md)

## Findings

1. **Three layers are standardized de facto.**
   - `AGENTS.md` (instructions), at the Agentic AI Foundation since its creation (2025-12-09).
   - Agent Skills (`SKILL.md`, on-demand capabilities): open spec originally from Anthropic, no foundation, 46 clients as of 2026-09-24.
   - MCP (tools), also at the AAIF; its current revision (2026-07-28) makes the protocol stateless, not the applications.

   Other protocols: ACP (editors–agents), A2A (Gemini CLI alone among the agents studied), AG-UI (application interfaces). [aaif-2025, agentskills-spec, mcp-2026-spec, acp, gemini-cli-docs, ag-ui — C]
2. **Claude Code reads `AGENTS.md` only as a fallback.** Since v2.1.277 (2026-09-18), it reads the `AGENTS.md` files, nested ones included, when there is no project `CLAUDE.md` ([capture](../archive/2-poc/capture/README.md)); reading both is set outside the repo. With third-party providers such as Bedrock, and without telemetry, this fallback exists only from v2.1.281 (2026-09-23, according to the docs). `CLAUDE.md` = `@AGENTS.md` remains the robust route, with no double reading. [claudecode-memory, claudecode-changelog — C]
3. **The standards fix formats, not semantics.** Claude Code, Codex, Gemini CLI and OpenCode concatenate nested `AGENTS.md` files. Codex stops at the launch folder (32 KiB combined by default); the others add those of the subfolders consulted, nearest first in OpenCode. Copilot favors the nearest. The same directory tree therefore yields different contexts. [claudecode-memory, codex-docs, gemini-cli-docs, opencode-docs, copilot-docs — C]
4. **`.agents/skills/` is the most widely shared location** (Codex, OpenCode, Gemini CLI, Copilot). Claude Code reads only `.claude/skills/` ([capture](../archive/2-poc/capture/README.md)), which OpenCode and Copilot also read. The same holds at workstation level: `~/.agents/skills/` plus a `~/.claude/skills` link serves Claude Code, Codex and OpenCode (capture, 2026-10-02). claude.ai upload and the Skills API reject any field outside the spec's 6; Codex and OpenCode ignore such fields. Shared skills must therefore stick to these 6 fields. [agentskills-spec, claudecode-skills, codex-docs, opencode-docs, gemini-cli-docs, copilot-docs — C]
5. **Hooks, subagents and commands diverge.**
   - Hooks: 33 events in Claude Code; 12 in Codex, 11 of them with Claude Code's names; 11 in Gemini CLI, 8 of them its own; JavaScript plugins in OpenCode.
   - Subagents: TOML in Codex, Markdown elsewhere.
   - Commands: absorbed by skills in Claude Code and Codex only.

   Hooks therefore cannot carry a common security rule. [claudecode-hooks, claudecode-skills, claudecode-subagents, codex-docs, gemini-cli-docs, opencode-agents, opencode-docs — C]
6. **Models are not interchangeable.** Claude Code officially supports only Claude. Codex accepts only the Responses protocol, from OpenAI or a compatible provider. OpenCode claims more than 75 providers. Anthropic prohibits third-party tools from using the Claude subscription; it blocked OpenCode (press, 2026-01-09), which has not bundled its access plugins since v1.3.0 (2026-03-22). [claudecode-gateway, claudecode-legal, codex-config, opencode-providers — C; venturebeat-2026-oauth — D] Since 2026-10, DeepSeek serves its models through an Anthropic-format endpoint and the Responses API, and documents their use in Claude Code, Codex and OpenCode: one low-cost model can run on all three harnesses. [deepseek-docs — C]
7. **The API layer converges without becoming compatible.** Convergences: effort levels, strict structured outputs and, at OpenAI since GPT-5.6, explicit cache breakpoints (4 at most) and cache prices aligned with those of Anthropic's 5-min cache. Divergences: state (encrypted reasoning at OpenAI), tool calls, cache duration (Anthropic 5 min or 1 h, OpenAI at least 30 min), default 24 h retention at OpenAI before GPT-5.6. Abstraction layers lose advanced features: Anthropic considers its OpenAI compatibility neither long-term nor production-ready; OpenAI calls its multi-provider adapters "best-effort, beta". [anthropic-effort-doc, anthropic-caching-doc, anthropic-openai-compat, openai-api-guides, openai-agents-sdk — C]
8. **Synchronization tooling is no longer needed for instructions**, thanks to read fallbacks and to `/import` in Claude Code (unavailable with third-party providers and without telemetry) and in Codex. These imports are one-off: MCP, hooks and permissions still need a generator. rulesync covers about 50 targets, but published 18 major versions from 2025-09-16 to 2026-09-24, and 7 more by 2026-10-01. [claudecode-memory, claudecode-features, codex-docs — C; rulesync, ruler — D]
9. **The ecosystem changes fast.** Roo Code shut down (2026-05-15); Gemini CLI is no longer served to consumer accounts (2026-06-18), replaced by Antigravity CLI, which is proprietary; Windsurf became Devin Desktop (2026-06-02); Continue joined Cursor (2026-06); SpaceX acquired Cursor (2026-08-14). Investing in a tool is risky; in standard files, not much. [roocode-shutdown, google-2026-antigravity-cli, cognition-2026-devindesktop, continue-cursor, cursor-2026-spacex — C]
10. **Skills shared across projects: precedence differs, installers exist.** When a skill exists at user and project level, Claude Code runs the personal one, Codex lists both, and OpenCode keeps one copy without a defined rule (source reading). The Agent Skills guide states the opposite convention: the project wins. Installers place one copy for all agents: `gh skill` (preview; copies, pins a version), Vercel's `skills` CLI (a canonical copy symlinked into each agent's folder; telemetry on by default) and rulesync (per-tool variants). [claudecode-skills, codex-docs, opencode-source, agentskills-spec, gh-skill, vercel-skills — C; rulesync — D]

## Proposed portable architecture

A self-sufficient base, plus thin adapters, generated and tested, that only improve ergonomics.

| Element | Base | Adapters |
|---|---|---|
| Instructions | Root `AGENTS.md` (nested if needed), no import syntax, under 32 KiB in total | `CLAUDE.md` = `@AGENTS.md` next to each `AGENTS.md`; Gemini: `context.fileName` |
| Skills | `.agents/skills/`, strict spec (6 fields) | Link or copy to `.claude/skills/`; Claude Code variants |
| MCP | Canonical list; remote HTTP servers, OAuth, pinned versions | Generated into `.mcp.json`, `.codex/config.toml`, `opencode.json` |
| Hooks | A few common events; standalone scripts | One adapter per tool; never carry security |
| Subagents | Markdown | TOML for Codex |
| Model and effort | Task → model × effort table ([A5](a5-model-adaptation.md)) | Each tool's configuration |
| Direct API | Multi-provider abstraction (Pydantic AI, AI SDK) | Native SDKs for cache, effort and strict outputs |
| Security | Container, egress proxy, central policy ([A9](a9-security.md)) | Native settings as a second layer |

## For the POC

- **Measures:** parity of the context actually loaded, skill trigger rate, cost and cache hit rate, guardrail parity against a forbidden command, project setup time.
- **Open questions:**
  - What is the real effect of hierarchy semantics?
  - Will the link to the whole `.claude/skills` folder, undocumented but working in v2.1.281 and v2.1.287 ([capture](../archive/2-poc/capture/README.md)), hold?
  - How much does adapter maintenance cost at the ecosystem's current pace?
  - What is lost by simulating, with a text instruction, a feature missing from a tool?
