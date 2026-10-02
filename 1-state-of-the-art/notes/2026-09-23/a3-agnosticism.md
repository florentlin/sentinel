# A3 — Agnosticism of an AI agent setup: standards, primitives, synchronization, API layer (as of 2026-09-23)

> **Method and limits.** The session's network proxy blocked most official doc sites (developers.openai.com, opencode.ai, geminicli.com, agentskills.io, agents.md, agentclientprotocol.com, cursor.com, docs.github.com, linuxfoundation.org, zed.dev, arxiv.org). Workaround: reading the **doc sources in the official GitHub repos** (clones from 2026-09-22/23: `openai/codex`, `sst/opencode` branch `dev`, `google-gemini/gemini-cli`, `agentskills/agentskills`, `agentsmd/agents.md`, `agentclientprotocol/agent-client-protocol`, `github/docs`, `openai/openai-openapi`, etc.), the Anthropic docs (accessible), the MCP registry and npm/PyPI metadata. For Codex, the public docs moved to developers.openai.com (blocked): the Codex facts come from the **source code and the config JSON Schema** (primary, but without the explanatory text). The web search budget ran out along the way; some facts therefore come only from search engine summaries and are flagged as such.
> **Source types:** `[official docs]`, `[official spec]`, `[official source code]` (code/schema published by the vendor), `[registry data]` (npm/PyPI/MCP registry), `[vendor blog]`, `[foundation press]`, `[press]`, `[community]`, `[preprint]`.

---

## Q1 — Shared standards: status, governance, adoption (AGENTS.md, Agent Skills, MCP, A2A, ACP, AG-UI, OTel GenAI); Claude Code and AGENTS.md

### Takeaway
In September 2026, three layers are de facto standardized for coding agents: **AGENTS.md** for instructions (AAIF / Linux Foundation governance), **Agent Skills (SKILL.md)** for on-demand capabilities (open spec originally from Anthropic, 46 clients listed, no foundation) and **MCP** for tools (2026-07-28 spec, stateless). **ACP** has established itself between editors and agents. **A2A** and **AG-UI** mostly concern agent frameworks, not coding CLIs. The **OTel GenAI** conventions are still at *Development* status. **Claude Code has read AGENTS.md natively since v2.1.277 (2026-09-18)**, but by default only as a *fallback* (if there is no CLAUDE.md), and not at all on Bedrock or the other third-party providers.

### Cited Findings

**AGENTS.md**
- The **Agentic AI Foundation (AAIF)** was created by the Linux Foundation on **2025-12-09** with three founding projects: MCP (Anthropic), goose (Block) and AGENTS.md (OpenAI). Platinum members: AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft, OpenAI. — [Linux Foundation, "LF Announces the Formation of the AAIF", 2025-12-09](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) `[foundation press]` (page blocked: content known only from search summaries).
- The agents.md site displays "stewarded by the Agentic AI Foundation" (Linux Foundation). It also claims use by "60k open-source projects", an **unverified promotional figure**. — [agentsmd/agents.md, site source, commit 2026-09-10](https://github.com/agentsmd/agents.md) `[official docs]`
- The site's compatibility list has **23 tools**: Codex, Amp, Jules, Cursor, Factory, RooCode, Aider, Gemini CLI, goose, Kilo Code, opencode, Phoenix, Zed, Semgrep, Warp, "Coding agent" (GitHub), VS Code, Ona, Devin, Windsurf, Autopilot & Coded Agents, Augment Code, Junie. **Claude Code is not on it yet** (list dated 2026-09-10). — [agents.md, CompatibilitySection.tsx](https://github.com/agentsmd/agents.md/blob/main/components/CompatibilitySection.tsx) `[official docs]`
- The semantics described by the site's FAQ are: "The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything." — [agents.md, FAQSection.tsx](https://github.com/agentsmd/agents.md/blob/main/components/FAQSection.tsx) `[official docs]`. **These semantics are not universal**: Claude Code and Codex concatenate the files (see Q2).
- **Claude Code and AGENTS.md** (official docs):
  - From **v2.1.277**, Claude Code reads `AGENTS.md` (and `.claude/AGENTS.md`) from the cwd and its ancestors, provided there is **no** `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` on that path.
  - The **"Project instructions"** setting accepts four values: `claude-md-or-agents-md` (default), `claude-md-and-agents-md`, `claude-md` and `managed-only`. It is set via `/config` or via `pluginConfigs["agents-md@builtin"].options.instructionFiles`. This setting is honored only in user settings, `--settings` or managed settings; it is **ignored in project/local settings**.
  - Files **not read**: `AGENTS.local.md`, `AGENTS.override.md`, anything under `.agents/`.
  - Feature **unavailable**: on Bedrock and the other third-party providers, or if telemetry is disabled ("feature flag fetching" is required); during the first session after an update; if the built-in `agents-md` plugin is disabled.
  - A personal `CLAUDE.local.md` **disables reading AGENTS.md**.
  - Recommended workaround: a `CLAUDE.md` containing `@AGENTS.md`. A `CLAUDE.md → AGENTS.md` symlink works, but Edit/Write refuse to write through a symlink, and Git on Windows checks the link out as a text file.
  - Source: [Anthropic, "How Claude remembers your project"](https://code.claude.com/docs/en/memory) `[official docs, accessed 2026-09-23]`
- In the press, this feature is described as an "AGENTS.md fallback" shipped on 2026-09-18. DevOps.com talks about a "built-in Claude Code Mod"; **the term "Mod" does not appear in the official docs**, which talk about a "built-in `agents-md` plugin". — [The Register, 2026-09-18](https://www.theregister.com/ai-and-ml/2026/09/18/anthropic-decides-to-support-openais-markdown-instructions-spec/5297588) `[press]`; [DevOps.com](https://devops.com/claude-code-adds-agents-md-fallback-cutting-instruction-file-sprawl/) `[press]` (known via search summaries; The Register blocked).
- Latest Claude Code version: 2.1.280, published on 2026-09-22. — [npm @anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code) `[registry data]`; [Claude Code changelog](https://code.claude.com/docs/en/changelog) `[official docs]`

**Agent Skills (SKILL.md)**
- Skill structure: a folder containing `SKILL.md` (required) and, optionally, `scripts/`, `references/`, `assets/`.
  - Frontmatter: `name` (≤ 64 characters; lowercase letters, digits, hyphens), `description` (≤ 1024), `license`, `compatibility` (≤ 500), `metadata` (string→string map), `allowed-tools` (experimental).
  - Progressive loading ("progressive disclosure"): metadata first, then the body (< 5000 tokens recommended), then the resources; `SKILL.md` must stay under 500 lines.
  - Source: [agentskills, specification.mdx, updated 2026-08-09](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) `[official spec]`
- Governance: format "originally developed by Anthropic, released as an open standard", open to contributions. **No foundation is mentioned** (unlike AGENTS.md and MCP). — [agentskills README](https://github.com/agentskills/agentskills) `[official docs]`. Published as an open standard on December 18, 2025. — [Unite.AI](https://www.unite.ai/anthropic-opens-agent-skills-standard-continuing-its-pattern-of-building-industry-infrastructure/) `[press, via search summary]`
- **46 clients listed**, including Claude Code, Claude, "ChatGPT & Codex", Gemini CLI, OpenCode, Cursor, GitHub Copilot, VS Code, Goose, Junie, Amp, Factory, OpenHands, Roo Code, Mistral Vibe, Kiro, TRAE, Spring AI, Databricks Genie Code, Snowflake Cortex Code, Tabnine and OpenClaw. — [agentskills, clients.jsx](https://github.com/agentskills/agentskills/blob/main/docs/snippets/clients.jsx) `[official docs]`
- **The spec does not mandate a location.** The implementation guide describes `.agents/skills/` (project and `~`) as a "widely-adopted convention for cross-client skill sharing"; some clients also scan `.claude/skills/`. — [agentskills, adding-skills-support.mdx](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx) `[official docs]`
- Claude Code follows the spec but adds extensions to it: invocation control, execution in a subagent, dynamic context injection.
  - Outside Claude Code (upload to claude.ai, Skills API), only the **6 spec fields** are accepted. An unknown field such as `argument-hint` causes a **blocking error**.
  - All documented skill locations are under `.claude/skills` (managed, `~/.claude`, project, nested, `--add-dir`). **`.agents/skills` is not mentioned.**
  - Source: [Anthropic, "Extend Claude with skills"](https://code.claude.com/docs/en/skills) `[official docs]`

**MCP (Model Context Protocol)**
- **Current spec: 2026-07-28** (release candidate from 2026-05-21). Main changes:
  - **stateless** core: end of the `initialize` exchange and of the `Mcp-Session-Id` header; version, identity and capabilities move into `_meta`;
  - `Mcp-Method` / `Mcp-Name` headers, which let gateways route and authorize without reading the body;
  - "Multi Round-Trip Requests" (`resultType: "input_required"`), which replace server-initiated requests;
  - cacheable lists (`ttlMs`, `cacheScope`);
  - auth hardening: validation of the `iss` (RFC 9207), binding to the issuing auth server, `application_type` in DCR; **DCR deprecated in favor of CIMD**;
  - **extensions framework**: Tasks, MCP Apps, Enterprise-Managed Authorization;
  - **deprecations** of Roots, Sampling, Logging and the HTTP+SSE transport, with a window of at least 12 months;
  - Tier 1 SDKs: TypeScript, Python, Go, C#; Rust in beta.
  - Source: [MCP Blog, "The 2026-07-28 Specification"](https://blog.modelcontextprotocol.io/posts/2026-07-28/) `[official spec/blog]`
- Timeline: 2025-11-25 spec ("anniversary release"); 2026 roadmap (2026-03-09); Den Delimarsky becomes Lead Maintainer (2026-04-08); Enterprise-Managed Authorization stable (2026-06-18); 2026-07-28 spec; new roadmap (2026-08-22). The blog states that the TS and Python SDKs exceed "1 billion total downloads" (**project figure**). — [MCP Blog, index](https://blog.modelcontextprotocol.io/posts/) `[vendor blog]`
- **Registry**: public API live (`/v0.1/servers`, alias `/v0`). Entries use the `server.json` format, schema **2025-12-11**, with status and `remotes` in `streamable-http`. — [MCP Registry API, query of 2026-09-23](https://registry.modelcontextprotocol.io/v0.1/servers?limit=1) `[registry data]`
- **Client adoption of the 2026-07-28 revision: uneven.**
  - Claude Code negotiates the 2026-07-28 revision only on the "v2 MCP client runtime" and with `MCP_PROTOCOL_NEGOTIATION=auto` (**opt-in**). It supports CIMD; SSE is deprecated there. — [Claude Code MCP](https://code.claude.com/docs/en/mcp), [env vars](https://code.claude.com/docs/en/env-vars) `[official docs]`
  - Gemini CLI 0.60.0 (2026-09-15) applies RFC 9207 in MCP OAuth. — [Gemini CLI changelog](https://github.com/google-gemini/gemini-cli/blob/main/docs/changelogs/latest.md) `[official docs]`
- **Version contradiction**: on npm, the latest version of `@modelcontextprotocol/sdk` is 1.30.0 (2026-07-27), whereas the Claude Code docs cite an "MCP TypeScript SDK 2.0" that adds the 2026-07-28 revision. The Python SDK `mcp` is at 2.2.0 (2026-09-07). — [npm](https://www.npmjs.com/package/@modelcontextprotocol/sdk), [PyPI](https://pypi.org/project/mcp/) `[registry data]`. The TS SDK v2 is probably published under another tag or name (**unverified**).

**A2A (Agent2Agent)**
- Transferred by Google to the Linux Foundation in June 2025. The project claims more than 150 organizations and integrations at Google, Microsoft and AWS after one year (April 2026). — [LF press, 2026-04-09](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) `[foundation press, via summary]`; [Google Open Source Blog, 2026-04](https://opensource.googleblog.com/2026/04/a-year-of-open-collaboration-celebrating-the-anniversary-of-a2a.html) `[vendor blog, via summary]`. **Self-reported** figures.
- **v1.0** was published in 2026 (Agent Cards signed with JWS, multi-tenancy). The date of **March 12, 2026** comes only from secondary sources. — [bex.co, 2026-07-11](https://bex.co/blog/2026/07/11/a2a-v1-linux-foundation-deploy-agent-handshake) `[community, via summary]`
- Among coding CLIs, **only Gemini CLI** uses A2A natively: "remote subagents" defined as `.md` files with frontmatter. — [Gemini CLI, remote-agents.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/remote-agents.md) `[official docs]`. No trace of A2A in the Claude Code, Codex or OpenCode docs consulted (**absence of evidence**, not evidence of absence).

**ACP (Agent Client Protocol, launched by Zed)**
- Stable protocol version: **1**. JSON-RPC transport over stdio. v1 and v2 schemas are published. — [ACP README](https://github.com/agentclientprotocol/agent-client-protocol) `[official docs]`
- Milestones, all official:
  - co-lead maintainer Sergey Ignatov (JetBrains), 2026-02-18;
  - **registry stabilized**, 2026-03-09;
  - Transports Working Group (WebSocket/HTTP for remote agents, with the Goose team), 2026-04-22;
  - Rust and TypeScript SDKs at 1.0, 2026-06-25;
  - **ACP v2 in Draft**, 2026-07-20.
  - Source: [ACP, docs/announcements](https://github.com/agentclientprotocol/agent-client-protocol/tree/main/docs/announcements) `[official docs]`. Latest npm version of `@agentclientprotocol/sdk`: 1.5.0 (2026-09-21). — [npm](https://www.npmjs.com/package/@agentclientprotocol/sdk) `[registry data]`
- Registry co-launched with JetBrains on 2026-01-28; ACP was the flagship feature of Zed 1.0 (2026-04-29); more than 50 agents registered at the end of June 2026. — [danilchenko.dev](https://www.danilchenko.dev/posts/agent-client-protocol/) `[community, via summary]`
- Agents listed:
  - via adapter: Claude ("Zed's SDK adapter"), **Codex CLI** ("ACP's adapter");
  - Cursor, Gemini CLI, **GitHub Copilot** ("public preview"), OpenCode, Goose, Junie, Kiro CLI, Mistral Vibe, Qwen Code, OpenHands, etc.
  - Source: [ACP, agents.mdx](https://github.com/agentclientprotocol/agent-client-protocol/blob/main/docs/get-started/agents.mdx) `[official docs]`
- **Native** support: `opencode acp` ([OpenCode, acp.mdx](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/acp.mdx)) and `gemini --acp` ([Gemini CLI, acp-mode.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/acp-mode.md)) `[official docs]`

**AG-UI**
- Agent ↔ interface interaction protocol, led by CopilotKit. It is event-driven (about 16 standard event types) and transport-independent (SSE, WebSockets, webhooks).
- Declared integrations: LangGraph, CrewAI, Microsoft Agent Framework, Google ADK, AWS Strands, Mastra, Pydantic AI, Agno, LlamaIndex, AG2, **Claude Agent SDK**.
- Sources: [ag-ui README](https://github.com/ag-ui-protocol/ag-ui) `[official docs]`. `@ag-ui/core` **1.0.0** was published on 2026-09-17. — [npm](https://www.npmjs.com/package/@ag-ui/core) `[registry data]`
- No support found in coding CLIs: AG-UI concerns agents embedded in applications, not dev agents.

**OpenTelemetry GenAI semantic conventions**
- With semconv **v1.42.0 (tag of 2026-06-12)**, all the `gen_ai.*`, including the MCP and OpenAI conventions, **move to a dedicated repo** (`open-telemetry/semantic-conventions-genai`) and are deprecated in the main repo. The latest release of the main repo is v1.44.0 (2026-08-04). — [semconv CHANGELOG](https://github.com/open-telemetry/semantic-conventions/blob/main/CHANGELOG.md) `[official docs]` (dates taken from the Git tags)
- The GenAI conventions are **overwhelmingly at "Development" status**: about 2,000 Development badges versus about 190 Stable, the latter mostly corresponding to reused general attributes. Repo active as of 2026-09-22. — [semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai) `[official docs]`
- Tool support:
  - Claude Code exports to OTel (`claude_code.token.usage`, `claude_code.cost.usage`) with a few `gen_ai.*` attributes (`gen_ai.request.model`, `gen_ai.response.id`, `gen_ai.tool.call.id`…). — [Claude Code Monitoring](https://code.claude.com/docs/en/monitoring-usage) `[official docs]`
  - Codex has an `[otel]` section (`exporter`, `trace_exporter`, `metrics_exporter`, `log_user_prompt`). — [Codex config.schema.json](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json) `[official source code]`
  - Gemini CLI has native OTLP export. — [Gemini CLI telemetry.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/telemetry.md) `[official docs]`
  - The OpenAI Agents SDK traces to OpenAI by default and recommends disabling this tracing without an OpenAI key. — [openai-agents-python, docs/models](https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md) `[official docs]`

### Inferences
- The portable base is **AGENTS.md + SKILL.md + MCP**. ACP is of interest only if IDE neutrality matters. A2A and AG-UI are out of scope for a POC centered on dev agents.
- The standards fix **file formats, not loading semantics**: hierarchy (concatenation or "nearest wins"), skill location, priorities. Real portability hinges on these semantics.
- For an agency where some clients mandate Bedrock or Vertex, **Claude Code's native AGENTS.md support is not reliable**. The explicit `@AGENTS.md` import remains the robust route.
- MCP 2026-07-28 is too recent to assume uniform support: internal servers must remain compatible with the previous revision.

### Gaps
- Number of AAIF members in 2026: more than 170 according to summaries, **unverified** in a primary source (LF site blocked).
- Normative content and exact date of A2A v1.0 not verified in a primary source.
- "GA" status of the MCP registry and number of servers listed: not verified.
- No information on a possible transfer of Agent Skills to the AAIF.
- Academic literature: the arXiv preprint 2603.14805 ("Knowledge Activation: AI Skills as the Institutional Knowledge Primitive for Agentic Software Development") was identified but **not read** (arXiv blocked). No peer-reviewed study on cross-agent portability was found.

---

## Q2 — Primitives by platform (Claude Code, Codex, OpenCode, Gemini CLI; Cursor and Copilot as second tier)

### Takeaway
The form converges: Markdown and YAML frontmatter, SKILL.md, MCP, Pre/PostToolUse hooks, JSON headless modes. The remaining divergences are the ones an agnostic model must absorb through adapters:
- file and directory names;
- **hierarchy semantics**: concatenation (Claude Code, Codex, Gemini), "first match" (OpenCode) or "nearest wins" (Copilot);
- **subagent format**: TOML for Codex, Markdown elsewhere;
- **command format**: TOML for Gemini, Markdown elsewhere, merged into skills for Claude Code;
- **hook mechanism**: JSON/TOML + shell, or JS plugins for OpenCode, with different event names;
- permission and sandbox models;
- **model choice**: Claude only (Claude Code), Responses API only (Codex), more than 75 providers (OpenCode), Gemini (Gemini CLI).

### Cited Findings

Reference versions: Claude Code **2.1.280** (2026-09-22); Codex CLI **0.156.1** (2026-09-23, tag `rust-v0.156.1`); OpenCode **1.18.32** (2026-09-21); Gemini CLI **0.60.0** (2026-09-15). — [npm @anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code), [npm @openai/codex](https://www.npmjs.com/package/@openai/codex), [npm opencode-ai](https://www.npmjs.com/package/opencode-ai), [npm @google/gemini-cli](https://www.npmjs.com/package/@google/gemini-cli) `[registry data]`

Abbreviated links in the table (all `[official docs]`, except Codex, which is `[official source code]`):
- **Claude Code**: [mem](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills), [sub](https://code.claude.com/docs/en/sub-agents), [hooks](https://code.claude.com/docs/en/hooks), [perm](https://code.claude.com/docs/en/permissions), [sbx](https://code.claude.com/docs/en/sandboxing), [mcp](https://code.claude.com/docs/en/mcp), [headless](https://code.claude.com/docs/en/headless), [sdk](https://code.claude.com/docs/en/agent-sdk/claude-code-features), [gw](https://code.claude.com/docs/en/llm-gateway), [gwp](https://code.claude.com/docs/en/llm-gateway-protocol).
- **Codex**: [schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json), [agents_md.rs](https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs), [hooks](https://github.com/openai/codex/tree/main/codex-rs/hooks/schema/generated), [docs/config.md](https://github.com/openai/codex/blob/main/docs/config.md), [skills](https://github.com/openai/codex/tree/main/codex-rs/ext/skills/src), [migration](https://github.com/openai/codex/tree/main/codex-rs/external-agent-migration/src), [sdk](https://github.com/openai/codex/blob/main/sdk/typescript/README.md).
- **OpenCode**: [rules](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/rules.mdx), [agents](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/agents.mdx), [commands](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/commands.mdx), [skills](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/skills.mdx), [plugins](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/plugins.mdx), [perm](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/permissions.mdx), [mcp](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/mcp-servers.mdx), [server](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/server.mdx), [sdk](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/sdk.mdx), [prov](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx), [config](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/config.mdx), [cli](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/cli.mdx).
- **Gemini CLI**: [gemini-md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md), [config](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md), [memport](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/memport.md), [skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [sub](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/subagents.md), [hooks](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/index.md), [cmds](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/custom-commands.md), [headless](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md), [routing](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/local-model-routing.md).

| Primitive | Claude Code 2.1.280 | Codex CLI 0.156.1 | OpenCode 1.18.32 | Gemini CLI 0.60.0 |
|---|---|---|---|---|
| **Instruction file(s)** ([mem]; [agents_md.rs]; [rules]; [gemini-md]) | `CLAUDE.md`: managed `/etc/claude-code/CLAUDE.md`, `~/.claude/CLAUDE.md`, `./CLAUDE.md` or `./.claude/CLAUDE.md`, `CLAUDE.local.md`. `AGENTS.md` as fallback (v2.1.277+) | `AGENTS.md`, with `AGENTS.override.md` taking priority locally. `project_doc_fallback_filenames` for other names (e.g. `CLAUDE.md`). User AGENTS.md supplied by the host (home) | `AGENTS.md` (project, walking up the tree) and `~/.config/opencode/AGENTS.md`. Fallback `CLAUDE.md` / `~/.claude/CLAUDE.md`. `instructions: [...]` (globs, remote URLs) | `GEMINI.md` (`~/.gemini/GEMINI.md`, then project and ancestors up to the trusted root, then subfolders). Configurable `context.fileName`, e.g. `["AGENTS.md","CONTEXT.md","GEMINI.md"]` |
| **Hierarchy semantics** | Concatenation from the root to the cwd. Subfolders loaded on demand. `CLAUDE.local.md` read after `CLAUDE.md` | Concatenates all the `AGENTS.md` from the project root (`.git` marker, adjustable via `project_root_markers`) to the cwd. Cap `project_doc_max_bytes` = **32,768 bytes** | "First matching file wins" in each category: `AGENTS.md` masks `CLAUDE.md` | Hierarchical concatenation (`/memory show`, `/memory reload`) |
| **Imports / targeted rules** ([mem]; [memport]) | `@path` (relative to the file, recursive, **4 levels max**). `.claude/rules/*.md` with `paths:` frontmatter (globs), and `~/.claude/rules/` | No import syntax found in the loader. `.codex/rules/*.rules` = *execpolicy* rules on commands, not instructions | Via the `instructions` array in `opencode.json` | `@file.md` (memport, cycle protection) |
| **Skills** ([skills] ×4) | `.claude/skills/<n>/SKILL.md`, `~/.claude/skills/`, managed, nested, plugins. Spec **plus extensions**. `.agents/skills` not documented | `.agents/skills` (from the repo root to the cwd), `~/.agents/skills`, `$CODEX_HOME/skills`, admin/system folder, plugins. Optional metadata `agents/openai.yaml`. Catalog ≤ **2% of context** (capped at 10k tokens) | `.opencode/skills`, `~/.config/opencode/skills`, `.claude/skills`, `~/.claude/skills`, `.agents/skills`, `~/.agents/skills`. Native `skill` tool. Per-skill permissions | `.gemini/skills` or alias `.agents/skills`; `~/.gemini/skills` or `~/.agents/skills`. Extension skills. `activate_skill` tool |
| **Custom commands** ([skills]; [migration]; [commands]; [cmds]) | **Merged into skills**. `.claude/commands/*.md` still read | Custom prompts **global only** (according to [rulesync](https://github.com/dyoshikawa/rulesync) `[community]`). The Claude/Cursor migration converts commands into **skills** | `.opencode/commands/*.md` and global. Frontmatter `description`, `agent`, `model`, `subtask`. `$ARGUMENTS` | **TOML**: `.gemini/commands/*.toml`, `~/.gemini/commands/`, namespacing by subfolder |
| **Subagents** ([sub]; [schema]; [agents]; [sub]) | Markdown + YAML in `.claude/agents/` and `~/.claude/agents/` (`tools`, `model`, `omitClaudeMd`…). Plus agent teams and dynamic workflows | Multi-agent **enabled by default** (`[agents]`). `[agents.<role>]` roles with `description`, `config_file` (TOML layer), `nickname_candidates`. `default_subagent_model`, `max_depth`. `.codex/agents/*.toml` files (according to [ruler](https://github.com/intellectronica/ruler) `[community]`) | Primary agents (Build, Plan) and subagents (General, Explore, Scout). Markdown in `.opencode/agents/` and global, or JSON. Invocation by `@mention` | Built-in subagents (enabled by default). Custom ones in Markdown in `.gemini/agents/*.md` (`kind: local`). Remote ones via **A2A** |
| **Hooks** ([hooks]; [hooks]; [plugins]; [hooks]) | `hooks` in `settings.json`. **33 events**, including SessionStart, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse(+Failure/Batch), Stop, SubagentStart/Stop, PreCompact/PostCompact, InstructionsLoaded, FileChanged, SessionEnd. Types: `command`, `http`, `prompt`, `agent`, `mcp_tool` | `[hooks]` in TOML (and `.codex/hooks.json` according to rulesync). **12 events**: SessionStart/End, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse, Stop, SubagentStart/Stop, PreCompact/PostCompact, Interrupt. JSON I/O schemas published. `allow_managed_hooks_only` | No declarative hooks: **JS/TS plugins** (e.g. `tool.execute.before`), loaded from the config or npm | **11 events** with **different names**: BeforeAgent/AfterAgent, BeforeModel/AfterModel, BeforeToolSelection, BeforeTool/AfterTool, PreCompress, SessionStart/End, Notification |
| **Permissions / sandbox** ([perm]; [sbx]; [schema]; [perm]) | allow / ask / deny rules. Modes `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`. Sandboxed Bash: Seatbelt (macOS), bubblewrap + socat (Linux/WSL2) | `sandbox_mode`: `read-only`, `workspace-write`, `danger-full-access`. `approval_policy`: `on-request`, `granular`, `never`. `[permissions]` profiles. *execpolicy*. Linux (bwrap) and Windows sandbox crates | `permission` allow / ask / deny per tool and per pattern (e.g. `"git *": "allow"`). Auto mode. `tools` deprecated since v1.1.1 | Policy engine, trusted folders, sandbox (Seatbelt on macOS, containers) |
| **MCP** ([mcp] ×4) | `.mcp.json` (project), `~/.claude.json`. stdio and streamable HTTP; SSE deprecated. OAuth, including CIMD. 2026-07-28 revision opt-in | `[mcp_servers]`: stdio (`command`) or `url` with `bearer_token_env_var`. OAuth (callback), `mcp_enterprise_managed_auth` | `mcp` local or remote. Automatic OAuth on 401. Organization defaults via `.well-known/opencode` | `mcpServers` in `settings.json`. OAuth (RFC 9207 since 0.60.0) |
| **Headless / SDK** ([headless]; [sdk]; [server]; [headless]) | `claude -p`, `--output-format` (json, stream-json). **Claude Agent SDK** (Python/TS) = Claude Code's engine, which loads CLAUDE.md, skills and hooks | Non-interactive mode `codex exec` (doc `docs/exec.md`). TS SDK `@openai/codex-sdk`: launches the CLI and exchanges JSONL events (threads, structured output). JSON-RPC app-server | `opencode run`. `opencode serve`: HTTP server, **OpenAPI 3.1**, port 4096. `@opencode-ai/sdk` | `gemini -p`; `--output-format` json or stream-json |
| **Models / providers** ([gw]; [gwp]; [schema]; [prov]; [routing]) | **Claude only**: Anthropic API, Bedrock, Google Cloud Agent Platform (formerly Vertex), Microsoft Foundry, Claude Platform on AWS. Gateways in Messages, Bedrock or Vertex formats. Non-Claude models via a gateway: "not supported" | `model_providers` (OpenAI-compatible `base_url`, `env_key`, **AWS SigV4** auth). **Wire API = `responses` only.** OSS: Ollama, LM Studio (`oss_provider`) | AI SDK + Models.dev: "**75+ providers**", local models. Usable subscriptions: ChatGPT Plus, GitHub Copilot, GitLab Duo | Gemini (API / Vertex). Local Gemma for routing only (experimental) |
| **Project / global config** ([mem]; [schema]; [config]; [config]) | `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed or server-managed. Plugins and marketplaces | `~/.codex/config.toml` (profiles, trust via `projects`); project `.codex/config.toml` (according to ruler/rulesync); admin-side `requirements.toml` | Priority order: remote `.well-known/opencode`, then `~/.config/opencode/opencode.json`, then `OPENCODE_CONFIG`, then project `opencode.json`, then `OPENCODE_CONFIG_CONTENT`, then managed | `~/.gemini/settings.json`, `.gemini/settings.json`. Extensions |
| **ACP** | Via Zed's adapter | Via an ACP adapter | Native (`opencode acp`) | Native (`gemini --acp`) |
| **Import from other agents** ([mem]; [migration]; [rules]; [config]) | `/import` (v2.1.213+): AGENTS.md, MCP servers, commands, subagents, skills. `/init` reads the Cursor and Copilot rules | `external-agent-migration` from Claude ("cla") and Cursor ("cur"): `settings.json` hooks, MCP (`.mcp.json`, `.claude.json`), commands → skills, subagents → TOML, memory import | Natively reads `CLAUDE.md`, `~/.claude/CLAUDE.md`, `.claude/skills` (can be disabled with `OPENCODE_DISABLE_CLAUDE_CODE*`) | `context.fileName`; alias `.agents/skills` |

Secondary platforms:
- **GitHub Copilot** (official docs, commit of 2026-09-23):
  - `AGENTS.md` can be placed anywhere; "the **nearest** AGENTS.md file in the directory tree will take precedence". Failing that, a single `CLAUDE.md` or `GEMINI.md` at the root. To these are added `.github/copilot-instructions.md` and `.github/instructions/NAME.instructions.md`. — [github/docs, custom-instructions-agents.md](https://github.com/github/docs/blob/main/data/reusables/copilot/custom-instructions-agents.md); [add-repository-instructions.md](https://github.com/github/docs/blob/main/content/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions.md) `[official docs]`
  - Skills in `.github/skills`, `.claude/skills` or `.agents/skills`, and in `~/.copilot/skills` or `~/.agents/skills`. Installation via `gh skill`. Applies to the cloud agent, code review, the CLI and the app. — [about-agent-skills.md](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/about-agent-skills.md) `[official docs]`
  - Hooks in `.github/hooks/*.json`. Events in camelCase, including `sessionStart`, `sessionEnd`, `userPromptSubmitted`, `preToolUse` (can approve or deny) and `postToolUse`. — [hooks.md](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/hooks.md) `[official docs]`
- **Cursor** (official docs inaccessible, **community** mapping): `AGENTS.md`, `.cursor/rules/*.mdc`, `.cursor/mcp.json`, `.cursor/skills/`, `.cursor/agents/`, `.cursor/hooks.json`, `.cursor/cli.json` (permissions). — [ruler README](https://github.com/intellectronica/ruler), [rulesync file-formats](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/file-formats.md) `[community]`
  - Cursor appears in the Agent Skills client list, in the AGENTS.md list and among the ACP agents (see Q1). Continue "joined Cursor" on 2026-06-18. — [rulesync supported-tools](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/supported-tools.md) `[community]`
- **Direct API access**: none of these primitives exists; they must be reimplemented (see Q4).
  - The agentskills guide describes how to add skills support to any agent: scan, catalog, activation. — [adding-skills-support.mdx](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx) `[official docs]`
  - Anthropic also exposes skills via its "Skills API" (6 validated frontmatter fields). — [CC skills](https://code.claude.com/docs/en/skills) `[official docs]`

### Inferences
- **Three structural friction points** for a "single source + adapters" model:
  1. the **instruction hierarchy**: the same tree of nested AGENTS.md produces a different context depending on the tool (concatenation, first found or nearest);
  2. **hooks**: neither the names, nor the JSON payloads, nor the mechanisms (shell or JS) match;
  3. **subagents**: TOML for Codex, and frontmatter fields specific to each tool.
- `.agents/skills/` is the most widely shared location (Codex, OpenCode, Gemini CLI, Copilot). **Claude Code is the exception**: it documents only `.claude/skills`.
- Codex accepts only the **Responses API** as wire API. A non-OpenAI model must therefore go through a Responses-compatible endpoint (Ollama, LM Studio, OpenRouter, LiteLLM proxy, Open Responses-compliant provider). Claude Code officially accepts only Claude.
- **Convergence is active and bidirectional**: Claude Code imports from other agents, Codex migrates from Claude and Cursor, OpenCode and Copilot read `CLAUDE.md` and `.claude/skills`. The friction comes from semantics more than from syntax.

### Gaps
- Official Codex docs (developers.openai.com) not consulted: exact syntax of `hooks.json`, documented locations of agent roles, status of `~/.codex/prompts` and of the global `AGENTS.md`. These points were deduced from the code and community sources.
- Official Cursor docs not consulted; everything about Cursor is community-sourced.
- Not verified: presence of an OS sandbox in OpenCode, OpenCode's OTel support, Claude Code's handling of symlinks in `.claude/skills` (the docs confirm it only for `.claude/rules/`).
- Relationship **Gemini CLI / "Google Antigravity CLI" (`agy`)**: rulesync v17 no longer lists a Gemini CLI target but "Google Antigravity IDE/CLI", with a "Gemini-lineage" discovery order `AGENTS.md`, `CONTEXT.md`, `GEMINI.md`. Yet the Gemini CLI repo remains active (v0.60.0 of 2026-09-15) with no deprecation notice. — [rulesync supported-tools](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/supported-tools.md) `[community]`; [Gemini CLI changelog](https://github.com/google-gemini/gemini-cli/blob/main/docs/changelogs/latest.md) `[official docs]`. **To be clarified** (rename, merge or coexistence).

---

## Q3 — Synchronization tools and practices (ruler, rulesync, imports, symlinks, native migrations)

### Takeaway
Two community tools dominate. **rulesync** is very active (v17.0.0 on 2026-09-21) and covers about 50 targets and 9 feature families, including hooks and permissions. **ruler** (v0.3.44, 2026-06-30) is simpler and centered on rules, MCP, skills and subagents. Vendors are internalizing migration (Claude Code `/import`, Codex `external-agent-migration`, OpenCode and Copilot fallbacks), which reduces the need for third-party tools for instructions but not for hooks, permissions and MCP. The ecosystem moves fast, so maintaining adapters therefore has a real cost.

### Cited Findings
- **ruler** (intellectronica):
  - single source: the `.ruler/` folder (Markdown), with nested loading;
  - propagation of **MCP servers** (`.mcp.json`, `.codex/config.toml`, `opencode.json`, `.gemini/settings.json`…), skills (`.claude/skills/`, `.agents/skills/` for Codex, `.opencode/skills/`, `.gemini/skills/`…) and subagents (`.claude/agents/`, `.codex/agents/*.toml`, `.cursor/agents/`, `.github/agents/`);
  - automatic addition of the generated files to `.gitignore`.
  - Source: [ruler README, latest commit 2026-08-19](https://github.com/intellectronica/ruler) `[community]`. npm 0.3.44 (2026-06-30), created on 2025-05-21. — [npm @intellectronica/ruler](https://www.npmjs.com/package/@intellectronica/ruler) `[registry data]`
- **rulesync** (dyoshikawa):
  - single source: `.rulesync/**`;
  - commands: `rulesync generate --targets "*" --features "*"`, `import` (from CLAUDE.md, `.cursorrules`, copilot-instructions) and `convert --from cursor --to copilot,claudecode`;
  - features: rules, ignore (deprecated in favor of permissions), mcp, commands, subagents, skills, hooks, permissions, checks;
  - "open standard" targets **AGENTS.md** and **AgentsSkills**;
  - **"simulated"** generation of commands, subagents and skills for tools that do not have them natively (e.g. Codex, Cursor);
  - **canonical hooks in camelCase**, translated to PascalCase for Claude Code, Codex, Goose, Qwen, and **emitted as a JS plugin for OpenCode** (`.opencode/plugins/rulesync-hooks.js`).
  - Sources: [rulesync README](https://github.com/dyoshikawa/rulesync), [supported-tools](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/supported-tools.md), [file-formats](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/file-formats.md) `[community]`. v17.0.0 on 2026-09-21, package created on 2025-06-18: **17 major versions in ~15 months**. — [npm rulesync](https://www.npmjs.com/package/rulesync) `[registry data]`
- **Ecosystem instability signals** (single source, community):
  - Roo Code is end of life (latest version v3.54.0 on 2026-05-15, repo archived; community continuation "Zoo Code");
  - Continue joined Cursor on 2026-06-18 (final v2.0.0);
  - Tabnine CLI went "Legacy" on 2026-09-15, and the new Tabnine CLI is an **OpenCode distribution**;
  - Kiro IDE and Kiro CLI have diverging subagent formats;
  - Antigravity 2.0 is split into IDE and CLI.
  - Source: [rulesync README, "Target and deprecation notes"](https://github.com/dyoshikawa/rulesync) `[community]`
- **Native mechanisms**:
  - Claude Code recommends `@AGENTS.md` in `CLAUDE.md` rather than a symlink (writes refused through the link, Windows problems). Symlinks are accepted in `.claude/rules/` (an external target requires approval). — [CC memory](https://code.claude.com/docs/en/memory) `[official docs]`
  - Claude Code `/init` reads `.cursor/rules/`, `.cursorrules` and `.github/copilot-instructions.md`; with `CLAUDE_CODE_NEW_INIT=1`, it also reads `AGENTS.md`, `.devin/rules/`, `.windsurf/rules/` and `.clinerules`. `/import` (v2.1.213+) makes a one-time copy of another agent's config. — same source
  - Codex `external-agent-migration`: see Q2. — [Codex source](https://github.com/openai/codex/tree/main/codex-rs/external-agent-migration/src) `[official source code]`
  - OpenCode accepts `instructions` (globs such as `.cursor/rules/*.md`, or remote URLs, e.g. `raw.githubusercontent.com`) and reads `CLAUDE.md` and `.claude/skills` as a fallback. — [OpenCode rules](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/rules.mdx) `[official docs]`
  - Gemini CLI lets you configure `context.fileName`. — [Gemini gemini-md.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md) `[official docs]`
  - Copilot accepts `CLAUDE.md`/`GEMINI.md` as alternatives and reads `.claude/skills`. — [github/docs](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/about-agent-skills.md) `[official docs]`
- **Skill distribution**: `gh skill` (GitHub CLI) installs skills from GitHub repos. — [about-agent-skills.md](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/about-agent-skills.md) `[official docs]`

### Inferences
- **For instructions**, third-party tooling becomes superfluous: a canonical `AGENTS.md` plus a one-line `CLAUDE.md` (`@AGENTS.md`) covers Codex, OpenCode, Copilot, Cursor, Claude Code and Gemini (the latter with `context.fileName`).
- **For skills**, `.agents/skills/` covers everything except Claude Code. An adapter is needed (copy or link to `.claude/skills/`), and the "core" skills must be kept to the strict spec.
- **For MCP, hooks, permissions and subagents**, a generator is still needed. rulesync is the most complete, but the cadence of its major versions requires **pinning a version** and testing the outputs in CI.
- rulesync's "simulated" generation is a form of **graceful degradation**: a missing feature becomes an instruction in the rules file.

### Gaps
- GitHub star counts, npm downloads and actual adoption of ruler and rulesync: **not obtained** (GitHub API and api.npmjs.org blocked).
- Other tools (Vercel's `skills` CLI, openskills, `agent-rules`, etc.): **not verified** (search budget exhausted).
- No independent study on the fidelity of conversions (e.g. translated hooks).

---

## Q4 — Direct API layer: multi-provider SDKs, gateways, API differences

### Takeaway
The two reference APIs converge on several points: effort levels `low` to `max`, caching with **explicit breakpoints** (OpenAI added them), strict structured outputs. They remain incompatible on three axes: **state** (Responses is stateful, with encrypted reasoning and `previous_response_id`), **tool call format** (`tool_use`/`tool_result` blocks versus `function_call`/`function_call_output` items) and **cache semantics** (TTL, price, retention). The abstraction layers (LiteLLM, AI SDK, Pydantic AI, OpenAI Agents SDK with adapters, Open Responses) cover the core but **degrade advanced features**, and the vendors document this themselves (compat "not production-ready", adapters "best-effort, beta").

### Cited Findings

| Dimension | Anthropic Messages | OpenAI Responses | Sources |
|---|---|---|---|
| **Effort / reasoning** | `output_config.effort`: `low`, `medium`, `high`, `xhigh`, `max` (depending on the model). Default `high`, except Claude Opus 5.5 (`medium`). `xhigh` is recommended for code and agentic work. "Adaptive" thinking. `thinking.budget_tokens` is **deprecated on 4.6 and rejected (400) from 4.7** | `reasoning.effort`: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` ("Not all reasoning models support every value"). `reasoning.encrypted_content` for stateless mode | [Anthropic, Effort](https://platform.claude.com/docs/en/build-with-claude/effort); [Extended thinking (legacy)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) `[official docs]`; [openai/openai-openapi, commit 2026-09-22](https://github.com/openai/openai-openapi) `[official spec]` |
| **Conversation state** | The client sends back the history; tool results come back in the next turn (`tool_result` + `tool_use_id`) | `previous_response_id`, Conversations API, `store`. "Responses-only" features (reasoning `mode`/`context`, tool search, WebSocket) are rejected on Chat Completions and on non-Responses backends | [Anthropic, Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) `[official docs]`; [openai-openapi](https://github.com/openai/openai-openapi); [Agents SDK, models](https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md) `[official docs]` |
| **Prompt caching** | Automatic `cache_control` (at the request level) or explicit breakpoints per block. TTL **5 min** (write ×1.25) or **1 h** (write ×2). Read ×0.1 | Implicit cache by default plus **`prompt_cache_breakpoint: {mode: "explicit"}`**. `prompt_cache_options`: minimum `ttl` (`30m`, the only value), `mode` `implicit` (1 implicit breakpoint + up to 3 explicit) or `explicit` (up to 4). `prompt_cache_key`. `prompt_cache_retention` (`in_memory`/`24h`) **deprecated**; **24 h retention by default** for organizations without ZDR, and **24 h only** for `gpt-5.5` and later | [Anthropic, Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) `[official docs]`; [openai-openapi](https://github.com/openai/openai-openapi) `[official spec]` |
| **Tool call format** | `tool_use` content blocks (`id`, `name`, `input` as an object) and `tool_result` (`tool_use_id`). `strict: true` on tools | `function_call` items (`call_id`, `name`, `arguments` as a **JSON string**, `namespace`…) and `function_call_output` | [Anthropic, Tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview); [openai-openapi](https://github.com/openai/openai-openapi) |
| **Structured outputs** | `output_config.format` (JSON Schema) and strict tool use, **GA** on the Claude API, AWS, Google Cloud and Foundry | `json_schema` + `strict` in the spec | [Anthropic, Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) `[official docs]`; [openai-openapi](https://github.com/openai/openai-openapi) |
| **Native cross-compatibility** | "OpenAI SDK compatibility" layer: "**not considered a long-term or production-ready solution**". `strict` ignored, **no prompt caching**, unsupported fields **silently ignored** | Open Responses: open spec "inspired by the OpenAI Responses API" (dated OpenAPI and conformance tests) | [Anthropic, OpenAI SDK compat](https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk) `[official docs]`; [openresponses/openresponses, commit 2026-07-15](https://github.com/openresponses/openresponses) `[official spec]` |

SDKs and gateways (versions recorded on 2026-09-23):
- **LiteLLM** 1.102.1 ([PyPI](https://pypi.org/project/litellm/) `[registry data]`):
  - SDK and proxy; unified Anthropic `/v1/messages` endpoint;
  - guides "Claude Code with Non-Anthropic Models" (2026-01-16) and "Claude Code with MCPs". — [LiteLLM cookbook, ai_coding_tool_guides](https://github.com/BerriAI/litellm/blob/main/cookbook/ai_coding_tool_guides/index.json) `[vendor docs]`
  - **Contradiction**: Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway". — [CC llm-gateway](https://code.claude.com/docs/en/llm-gateway) `[official docs]`. Technically feasible, officially unsupported.
- **Gateways for Claude Code**: must expose the Anthropic Messages format (`/v1/messages`), Bedrock InvokeModel or Google Cloud rawPredict, and forward `anthropic-beta` and `anthropic-version` as is; "a gateway that doesn't forward [new capabilities] breaks the corresponding features". — [CC gateway protocol](https://code.claude.com/docs/en/llm-gateway-protocol) `[official docs]`
- **OpenRouter** (via the Pydantic AI docs):
  - its Responses API uses the same TTL and usage fields as OpenAI;
  - "provider sticky routing" for cache locality;
  - `openrouter_reasoning` parameter;
  - Pydantic AI **does not translate** its `CachePoint` into OpenAI breakpoints via OpenRouter;
  - forced `tool_choice` incompatible with the thinking of routed `anthropic/` models.
  - Source: [pydantic-ai, docs/models/openrouter.md](https://github.com/pydantic/pydantic-ai/blob/main/docs/models/openrouter.md) `[official docs]`
- **Pydantic AI** 2.48.0 ([PyPI](https://pypi.org/project/pydantic-ai/)): provider pages for anthropic, bedrock, cerebras, cohere, google, groq, huggingface, mistral, ollama, openai, **openai-codex**, openrouter, snowflake, xai, zai, **github-copilot**. — [docs/models](https://github.com/pydantic/pydantic-ai/tree/main/docs/models) `[official docs]`. Pydantic AI is also integrated with AG-UI and appears among the ACP clients (see Q1).
- **OpenAI Agents SDK** 0.22.3 ([PyPI](https://pypi.org/project/openai-agents/)):
  - `OpenAIResponsesModel` recommended;
  - non-OpenAI models via a compatible endpoint (in **Chat Completions** "because many LLM providers still do not support the Responses API"), or via the **LiteLLM** and **Any-LLM** adapters on a "best-effort, beta basis";
  - usage sometimes not reported, structured outputs and tool calling to be validated per backend.
  - Source: [docs/models/index.md](https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md) `[official docs]`. `any-llm-sdk` 1.28.0. — [PyPI](https://pypi.org/project/any-llm-sdk/) `[registry data]`
- **Vercel AI SDK** (`ai` 7.0.112, [npm](https://www.npmjs.com/package/ai)): it is OpenCode's provider layer, with Models.dev. — [OpenCode providers](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx) `[official docs]`
- **SDKs tied to an agent**: Claude Agent SDK in TS 0.3.280 and Python 0.2.158 (Claude only, same providers as Claude Code); Codex SDK TS 0.156.1 (launches the Codex CLI, hence Responses only); `@opencode-ai/sdk` 1.18.32 (HTTP client of the OpenCode server, hence multi-provider by construction). — [npm](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk), [PyPI](https://pypi.org/project/claude-agent-sdk/), [Codex SDK README](https://github.com/openai/codex/blob/main/sdk/typescript/README.md), [OpenCode sdk.mdx](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/sdk.mdx) `[registry data / official docs]`
- **Subscriptions and third-party harnesses**: OpenCode states that plugins make it possible to use Claude Pro/Max and that "**Anthropic explicitly prohibits this**"; these plugins are no longer included as of OpenCode 1.3.0. By contrast, ChatGPT Plus, GitHub Copilot and GitLab Duo can be used "with zero setup". — [OpenCode providers](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx) `[official docs, OpenCode's point of view]`
  - **Internal inconsistency**: the same page still describes the "Claude Pro/Max" option of `/connect`.
  - Anthropic's official position **not consulted**.

### Inferences
- **Effort mapping**: over `low` to `max`, a 1:1 mapping between OpenAI and Anthropic is plausible, but `none` and `minimal` have no Anthropic equivalent and the defaults differ (`high` versus `medium` depending on the model). An explicit per-model mapping table is needed.
- **Caching**: both APIs now have explicit breakpoints (4 maximum), which makes a "cache point" abstraction realistic. But the TTLs (5 min / 1 h versus 30 min minimum), the prices and the **24 h default retention at OpenAI** differ. This last point affects an agency's **client data confidentiality** (check ZDR).
- **Reasoning**: OpenAI's encrypted state (`encrypted_content`, `previous_response_id`) and Anthropic's thinking blocks are **not transferable** from one provider to the other. Switching models mid-conversation loses the reasoning, and Claude Code documents that a model change results in a turn without cache ([CC, prompt caching](https://code.claude.com/docs/en/prompt-caching) `[official docs]`).
- **Recommended architecture** for direct access: an abstraction layer (Pydantic AI or AI SDK) for 80% of cases, and the native SDK for advanced features (breakpoints, `max` effort, strict structured outputs). Use a gateway (LiteLLM) for governance (keys, budgets, logs), not to "disguise" one model as another.

### Gaps
- The Gemini API parameters (thinking level or budget, implicit or explicit caching) and its OpenAI compatibility layer were not consulted.
- OpenAI cache pricing (read discount): not verified (OpenAI docs blocked).
- Backers and adoption of Open Responses: not verified.
- Official OpenRouter docs: not consulted (only via Pydantic AI).

---

## Q5 — What is not portable, and graceful degradation strategies

### Takeaway
What is not portable is concentrated in four areas: (a) proprietary extensions of the common primitives (Claude-specific skill frontmatter, rich hooks, conditional rules); (b) tool-specific orchestration features (agent teams, workflows, plugins and marketplaces, OpenCode's HTTP server, Gemini's A2A); (c) the model layer (reasoning, cache, subscription auth); (d) runtime conditions (AGENTS.md reading disabled on third-party providers, MCP revision opt-in). The strategy is to aim for an **explicit lowest common denominator** and to add **optional per-tool overlays**, generated and tested.

### Cited Findings

| Non-portable element | Where | Why | Proposed degradation | Sources |
|---|---|---|---|---|
| Skill frontmatter extensions (`argument-hint`, invocation, `context` fork, dynamic injection) | Claude Code | Outside the 6 spec fields; blocking error on claude.ai and the Skills API | "Core" skills strictly conforming to the spec in `.agents/skills`; Claude-only variants in `.claude/skills` | [CC skills](https://code.claude.com/docs/en/skills); [spec](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) |
| Conditional rules (`paths:` in `.claude/rules`, `.github/instructions/*.instructions.md` per path for Copilot, Cursor `.mdc`) | CC, Copilot, Cursor | No equivalent in Codex or Gemini; OpenCode's `instructions` are not conditional | Nested per-folder `AGENTS.md` (read by CC, Codex, Copilot, OpenCode); also generate the conditional formats | [CC memory](https://code.claude.com/docs/en/memory); [Copilot](https://github.com/github/docs/blob/main/content/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions.md); [rulesync](https://github.com/dyoshikawa/rulesync/blob/main/docs/reference/file-formats.md) |
| Rich hooks (33 events; `http`, `prompt`, `agent`, `mcp_tool` types) | Claude Code | Codex has 12 events with similar names, Gemini 11 with different names, Copilot uses camelCase, OpenCode JS plugins | Common core: SessionStart, UserPromptSubmit, Pre/PostToolUse, Stop. Standalone scripts that read the JSON on stdin, with one payload adapter per tool. **Critical controls enforced by the sandbox and permissions, not by hooks alone** | [CC hooks](https://code.claude.com/docs/en/hooks); [Codex hooks](https://github.com/openai/codex/tree/main/codex-rs/hooks/schema/generated); [Gemini hooks](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/index.md); [Copilot hooks](https://github.com/github/docs/blob/main/content/copilot/concepts/agents/hooks.md) |
| Model-level hooks (BeforeModel/AfterModel, BeforeToolSelection) | Gemini CLI | No equivalent elsewhere | Move these policies into an LLM gateway | [Gemini hooks](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/index.md) |
| TOML subagents; `AGENTS.override.md`; *execpolicy*; permission profiles | Codex | Codex-specific formats | Define subagents canonically in Markdown and generate the TOML (Codex's migration already does this) | [Codex schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json); [migration](https://github.com/openai/codex/tree/main/codex-rs/external-agent-migration/src) |
| TOML commands; extensions; remote A2A subagents | Gemini CLI | Own formats and protocol | Prefer skills over commands (convergence); generate the TOML | [Gemini cmds](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/custom-commands.md) |
| Plugins and marketplaces, output styles, agent teams, dynamic workflows, routines, channels, `/goal`, auto memory | Claude Code | Proprietary | To be treated as optional "accelerators", outside the base | [CC docs index](https://code.claude.com/docs/llms.txt) |
| Remote config `.well-known/opencode`, OpenAPI HTTP server, JS plugins | OpenCode | Proprietary | Same | [OpenCode config](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/config.mdx) |
| AGENTS.md reading on Bedrock or third-party providers, or with telemetry turned off; `CLAUDE.local.md` masking AGENTS.md | Claude Code | Depends on feature flags and file priority | `CLAUDE.md` with `@AGENTS.md` (robust in all cases) | [CC memory](https://code.claude.com/docs/en/memory); [feature availability](https://code.claude.com/docs/en/feature-availability) |
| Non-Claude models in Claude Code; non-Responses models in Codex | CC, Codex | Vendor choices | Reserve multi-model use for OpenCode or the direct API; for Codex, go through a Responses-compatible endpoint | [CC gateway](https://code.claude.com/docs/en/llm-gateway); [Codex schema](https://github.com/openai/codex/blob/main/codex-rs/core/config.schema.json) |
| Subscription auth (Claude Pro/Max) in a third-party harness | Anthropic | Prohibited according to OpenCode | API keys or enterprise gateway | [OpenCode providers](https://github.com/sst/opencode/blob/dev/packages/web/src/content/docs/providers.mdx) |
| MCP 2026-07-28 revision (stateless, CIMD, extensions) | All | Uneven client support (opt-in in CC) | Backward-compatible servers; prefer remote HTTP servers with OAuth, portable across clients | [MCP 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/); [CC env vars](https://code.claude.com/docs/en/env-vars) |

### Inferences
- **Principle**: the portable base (AGENTS.md, spec-conformant skills, canonical MCP list) must remain **functionally sufficient** on its own. Per-tool overlays should only improve ergonomics, never carry a security or compliance rule.
- **Degradation by "simulation"**: a capability absent from a tool (command, subagent) can be rewritten as a textual instruction (rulesync approach). The resulting loss of reliability is to be measured in the POC.
- **Security**: hooks diverge too much to serve as a universal safeguard. Guarantees must come from each tool's native sandbox and permissions (configured one by one) and/or from a gateway.

### Gaps
- No published measurement of the quality loss when moving from a native primitive to its "simulated" version, nor of the effect of hierarchy differences on agent behavior.

---

## Implications for the POC / open questions

**Architecture proposal (single source + thin adapters), to be tested:**
1. Canonical `AGENTS.md` at the root (and nested as needed), in plain Markdown, **without import syntax** (Codex has none), under 32 KiB combined (Codex's cap). Alongside it, `CLAUDE.md` = `@AGENTS.md` plus the Claude-specific content, which stays robust on Bedrock/Vertex and with a `CLAUDE.local.md`. For Gemini, `context.fileName: ["AGENTS.md","GEMINI.md"]`.
2. `.agents/skills/` in **strict spec** (6 fields), read natively by Codex, OpenCode, Gemini and Copilot, with a `.claude/skills/` adapter (copy or symlink, to be validated).
3. Canonical MCP list (YAML) generated into `.mcp.json`, `.codex/config.toml`, `opencode.json` and `.gemini/settings.json`. Prefer remote HTTP servers with OAuth and pin the revisions.
4. Canonical hooks: a few common events, standalone scripts, one adapter per tool. Safeguards in the native sandbox and permissions.
5. Canonical Markdown subagents, generated as TOML for Codex.
6. Model × effort table per platform; for the direct API, an abstraction (Pydantic AI or AI SDK) with an escape hatch to the native SDKs.
7. Generator: **pinned rulesync** or an in-house script. Run a drift check in CI (generated files versioned or verified).

**Possible measurements for the POC:**
- parity of the context actually loaded per tool (`/context`, `/memory`, `/memory show`);
- skill trigger rate;
- token cost and cache hit rate;
- hook parity, tested with "forbidden command" scenarios;
- onboarding time for a new client project.

**Open questions:**
- Actual effect of the hierarchy semantics (concatenation, first found, nearest) on behavior with nested AGENTS.md.
- Does Claude Code follow symlinks in `.claude/skills`?
- Status of Gemini CLI / Antigravity CLI.
- Maintenance cost given the ecosystem's cadence (17 rulesync major versions in ~15 months, market exits of Roo Code and Continue).
- Confidentiality: 24 h default cache retention at OpenAI outside ZDR; terms of service of subscriptions in third-party harnesses.
- OTel mapping when the GenAI conventions are still at *Development* status and changed repos in June 2026 (semconv v1.42.0).
