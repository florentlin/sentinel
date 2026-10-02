# Decision points (hooks) and a shared skills directory (2026-10-02)

Research note, 2026-10-02. Scope: where a small "decision model" can be invoked during a session in Claude Code, Codex CLI and OpenCode, and how one workstation-level skills directory can feed all three.

## Method and versions read

| Tool | Version checked | Primary sources read on 2026-10-02 |
|---|---|---|
| Claude Code | 2.1.287 (npm `@anthropic-ai/claude-code`, published 2026-10-01T16:59Z) | Markdown docs at `code.claude.com/docs/en/*.md` (hooks, hooks-guide, skills, mcp, env-vars, model-config, costs, permission-modes, tools-reference, mods pages, Agent SDK pages), changelog; repo `anthropics/claude-code` at `52c76441` (2026-10-01) for `mods/types` |
| Codex CLI | 0.160.0 (npm `@openai/codex`, 2026-10-01T20:26Z); 0.159.3 also checked | Docs at `learn.chatgpt.com/docs/*.md` (`developers.openai.com/codex/*` redirects there): hooks, build-skills, config-reference, auto-review, app-server, extend/mcp; source `openai/codex` at tags `rust-v0.160.0` (`a956835d`, 2026-10-01) and `rust-v0.159.3` (`01fc69f4`, 2026-09-30) |
| OpenCode | 1.18.34 (npm `opencode-ai`, 2026-09-30T22:38Z) | Docs at `opencode.ai/docs/*` ("Last updated: Oct 2, 2026"): plugins, skills, tools, permissions, mcp-servers, config, sdk, server; `opencode.ai/config.json`; source `sst/opencode` at tag `v1.18.34` (`aec0b9a6`) |
| Agent Skills | spec page, no version | `agentskills.io/specification.md`, `agentskills.io/client-implementation/adding-skills-support.md`; repo at `69ef37e9` (2026-08-09) |
| Sync tools | see B3 | npm registry (`registry.npmjs.org`), downloads API (`api.npmjs.org`, week 2026-09-24 to 2026-09-30), repos cloned 2026-10-02, `cli.github.com/manual` |

Access limits: `github.com` web pages and `api.github.com` returned 403 through the proxy, so no GitHub issue or release page was read. Release facts come from git tags (anonymous clone) and npm. Nothing was run hands-on; behaviour claims rest on docs or source code, and source-only findings are marked "(source)". Inferences are marked "(inference)".

---

## A. Invocation points for a decision model

### A1. Hook and plugin events

**Claude Code: 33 settings-hook events, 5 handler types, plus "mods" since 2.1.287.**

- Events in the "Hook lifecycle" table: SessionStart, Setup, UserPromptSubmit, UserPromptExpansion, PreToolUse, PermissionRequest, PermissionDenied, PostToolUse, PostToolUseFailure, PostToolBatch, Notification, MessageDisplay, SubagentStart, SubagentStop, TaskCreated, TaskCompleted, Stop, StopFailure, TeammateIdle, InstructionsLoaded, ConfigChange, CwdChanged, DirectoryAdded, FileChanged, WorktreeCreate, WorktreeRemove, PreCompact, PostCompact, PreModelSwitch, PostModelSwitch, Elicitation, ElicitationResult, SessionEnd. Source: [hooks reference](https://code.claude.com/docs/en/hooks), read 2026-10-02.
- Handlers: "Hooks are user-defined shell commands, HTTP endpoints, MCP tool calls, LLM prompts, or subagents" (`command`, `http`, `mcp_tool`, `prompt`, `agent`). Same page.
- Mods (new in 2.1.287): "A plugin can also register hooks as JavaScript functions that Claude Code calls in its own process" ([hooks reference](https://code.claude.com/docs/en/hooks)); "Mods require Claude Code v2.1.287 or later, and they're on by default" ([mods overview](https://code.claude.com/docs/en/plugins/mods/overview)). Changelog 2.1.287 (2026-10-01): "Added Claude Mods: plugins may now modify deeper behavior" ([changelog](https://code.claude.com/docs/en/changelog)).
- Mod events relevant here ([mods reference](https://code.claude.com/docs/en/plugins/mods/reference)): `tool.call` (deny, answer with `{ result }`, or pass on), `tool.check` (returns `allow`/`ask`/`deny`), `tool.describe`, `prompt.submit` (rewrite, add `context`, or `{ drop }`), `prompt.section`, `prompt.context`, `prompt.attachment`, `skill.prompt`, `turn.start`/`turn.step`/`turn.complete` (`turn.step` can switch `model` per request), `agent.offer` (withhold a subagent type), `agent.spawn`, `command.run`, `session.*`, and every settings-hook event as `classic.<Event>`. A mod hook's own time limit is 10 s, "not counting time inside `next` or a mods API call".

**Codex CLI: 12 events, handlers `command` and `mcp_tool` only.**

- Events: SessionStart, SessionEnd, SubagentStart, SubagentStop, PreToolUse, PermissionRequest, PostToolUse, PreCompact, PostCompact, UserPromptSubmit, Stop, Interrupt ([Codex hooks](https://learn.chatgpt.com/docs/hooks), read 2026-10-02). The generated schemas in `codex-rs/hooks/schema/generated` at `rust-v0.160.0` cover the same 12 (source).
- "`command` and `mcp_tool` handlers are supported. `prompt` and `agent` handlers are parsed but skipped." (same page). Source confirms: `"skipping prompt hook in {}: prompt hooks are not supported yet"` (`codex-rs/hooks/src/engine/discovery.rs`, `rust-v0.160.0` and `rust-v0.159.3`).
- Non-managed hooks "must be reviewed and trusted before they run" (via `/hooks` in the CLI; `--dangerously-bypass-hook-trust` for one-off automation), which matters for deploying a decision-model hook.
- Tool coverage: PreToolUse/PostToolUse see shell, `apply_patch`, MCP tools and "Other local function tools", but not "Hosted tools, such as `WebSearch`".

**OpenCode: no declarative hooks; JS/TS plugins.**

- "Plugins allow you to extend OpenCode by hooking into various events and customizing behavior." ([plugins](https://opencode.ai/docs/plugins/), last updated 2026-10-02). The page documents bus events received via the `event` hook (`command.executed`, `file.edited`, `permission.asked`, `permission.replied`, `session.created`/`idle`/`compacted`/…, `todo.updated`, `tui.*`) and a few hooks (`tool.execute.before`/`after`, `shell.env`, `experimental.session.compacting`).
- The full hook surface is only in the type definitions, `packages/plugin/src/index.ts` at `v1.18.34` (source): `event`, `config`, `tool`, `auth`, `provider`, `chat.message`, `chat.params`, `chat.headers`, `permission.ask`, `command.execute.before`, `tool.execute.before`, `shell.env`, `tool.execute.after`, `experimental.chat.messages.transform`, `experimental.chat.system.transform`, `experimental.provider.small_model`, `experimental.session.compacting`, `experimental.compaction.autocontinue`, `experimental.text.complete`, `tool.definition`.
- `question.asked`, `question.replied` and `question.rejected` events exist in code but are not in the published event list (source).
- A V2 plugin API also ships (`@opencode-ai/plugin` exports `./v2/promise`, `./v2/effect`, including a skill `transform` hook). It is undocumented on opencode.ai and was not investigated further.

### A2. Answering the agent's questions and permission requests programmatically

**Claude Code: yes for both, documented.**

- *AskUserQuestion* via PreToolUse (matcher `AskUserQuestion`) returning `permissionDecision: "allow"` plus `updatedInput`. The tool input has an `answers` field: "Optional. Maps question text to the selected option label. Multi-select answers join labels with commas. Claude doesn't set this field; supply it via `updatedInput` to answer programmatically". Also: "`"allow"` skips the permission prompt, except for … `AskUserQuestion` and `ExitPlanMode`, which need `updatedInput` paired with it", and "For `AskUserQuestion`, echo back the original `questions` array and add an `answers` object mapping each question's text to the chosen answer." ([hooks reference](https://code.claude.com/docs/en/hooks), PreToolUse decision control).
  - In `-p` mode the tool is only offered when a permission host exists (e.g. `--permission-prompt-tool`). `permissionDecision: "defer"` then ends the run with `stop_reason: "tool_deferred"`, and the caller answers on `--resume`. "Claude Code honors this value only in non-interactive mode with the `-p` flag." Same page.
  - Agent SDK equivalent: AskUserQuestion "triggers your `canUseTool` callback" and the app returns `answers` ([Agent SDK: approvals and user input](https://code.claude.com/docs/en/agent-sdk/user-input)).
  - Mods: a `tool.call` hook can "answer it without running the tool". "To answer a call yourself, return an object with a `result` field … no permission prompt appears and the tool doesn't run" ([mods events](https://code.claude.com/docs/en/plugins/mods/events)). The types say core "validates a hook's answer against the tool's output schema" (`mods/types/claude-code.d.ts`, `52c76441`), but the AskUserQuestion output schema is generated per build and not published. Applying this to AskUserQuestion is plausible but **unverified**.
  - Prompt hook variant (inference): a `type: "prompt"` PreToolUse hook on AskUserQuestion with `continueOnBlock: true` returns `ok: false` and its `reason` "to Claude as the tool error so it can adjust and continue". A model can thus decline the question and put a suggested answer in the reason. The docs do not describe this use.
- *PermissionRequest* via `hookSpecificOutput.decision`: "`"allow"` grants the permission, `"deny"` denies it. Deny and ask rules are still evaluated" (same page). On allow it also accepts `updatedInput` and `updatedPermissions` (`addRules`, `setMode`, …); on deny it accepts `message` and `interrupt`. "Only the `decision` object can grant or deny the request."
  - It fires only when Claude Code is about to prompt. In `-p` runs, background subagents auto-deny if no hook decides.
  - Handler types: `command`, `http`, `mcp_tool`, `prompt`; "To allow or deny from a hook, return the decision object from a command or HTTP hook", and for prompt hooks "`PermissionRequest`: `ok: false` has no effect". Changelog 2.1.280 (2026-09-22): agent hooks no longer run there "since its answer could never allow or deny the request". Whether a prompt hook's `ok: true` grants is **not stated**.
  - Alternative: PreToolUse `permissionDecision` `allow`/`deny`/`ask`/`defer`, with precedence "`deny` > `defer` > `ask` > `allow`". A hook `allow` can't bypass deny rules or MCP tools marked `requiresUserInteraction` ([hooks guide](https://code.claude.com/docs/en/hooks-guide)).
  - Mods: `tool.check` "fires after the permission rules and the settings hooks have decided" and can return `allow`/`ask`/`deny`, including over a non-managed PreToolUse block ([mods events](https://code.claude.com/docs/en/plugins/mods/events)).
  - MCP elicitations (a server asking the user) can be answered by an `Elicitation` hook (`action` accept/decline/cancel plus `content`).

**Codex CLI: permissions yes; questions only through an app-server client.**

- *Question tool* `request_user_input`: by default only usable in Plan mode (`allows_request_user_input` matches `Plan` only; `default_mode_request_user_input` feature extends it). Source: `codex-rs/protocol/src/config_types.rs`, `tools/src/tool_config.rs` at `rust-v0.160.0`.
  - PreToolUse fires for it, since local function tools are covered (docs "Tool coverage"; source: default `pre_tool_use_payload` in `core/src/tools/registry.rs`). A hook can deny, or rewrite with `permissionDecision: "allow"` + `updatedInput`.
  - The tool's arguments contain only `questions` (`RequestUserInputToolArgs`), and answers come from the client through `session.request_user_input(...)` (source). So a hook **cannot supply answers** (inference from source).
  - `codex exec` rejects the call: "request_user_input is not supported in exec mode for thread …" (`exec/src/lib.rs`, source).
  - Programmatic answering is possible from an app-server client: "`tool/requestUserInput` - prompt the user with 1-3 short questions for a tool call (experimental)" ([Codex App Server](https://learn.chatgpt.com/docs/app-server)). Approvals arrive there too as `item/commandExecution/requestApproval` and `item/fileChange/requestApproval` server requests.
- *PermissionRequest*: "runs when Codex is about to ask for approval, such as a shell escalation or managed-network approval. It can allow the request, deny the request, or decline to decide". `decision.behavior` is `allow` or `deny` (+ `message`). "If multiple matching hooks return decisions, any `deny` wins." "Don't return `updatedInput`, `updatedPermissions`, or `interrupt` for `PermissionRequest`; those fields are reserved for future behavior and fail closed today." ([Codex hooks](https://learn.chatgpt.com/docs/hooks)).
- PreToolUse can deny or rewrite (`updatedInput` only with `allow`). "`permissionDecision: "ask"`, legacy `decision: "approve"`, `continue: false`, `stopReason`, and `suppressOutput` are parsed but not supported yet."

**OpenCode: yes via events plus HTTP API; the `permission.ask` hook appears dead.**

- *Question tool* `question` ("This tool allows the LLM to ask the user questions during a task", [tools](https://opencode.ai/docs/tools/)). It is enabled for the app/cli/desktop clients or with `OPENCODE_ENABLE_QUESTION_TOOL` (source, `tool/registry.ts`).
  - The service publishes `question.asked` and waits for a reply. The server exposes `POST /question/{requestID}/reply` with `answers` and `POST /question/{requestID}/reject` (source: `server/routes/instance/httpapi/groups/question.ts`; present in the v2 SDK, absent from the published Server page).
  - A plugin can listen with `event` and reply over HTTP using `serverUrl` (inference; no documented example).
- *Permissions*: the plugin type declares `"permission.ask"?: (input: Permission, output: { status: "ask" | "deny" | "allow" })`. In `v1.18.34` no call site triggers it anywhere in `packages/opencode/src` or `packages/core/src`; other hooks are called via `plugin.trigger("…")` (source grep). It is therefore **inert** in this version (source; GitHub issues could not be checked).
  - Working path: `permission.asked` event, then reply. Published: "`POST /session/:id/permissions/:permissionID` Respond to a permission request, body: `{ response, remember? }`" ([server](https://opencode.ai/docs/server/)); SDK `postSessionByIdPermissionsByPermissionId` ([SDK](https://opencode.ai/docs/sdk/)). Replies are `once`, `always` or `reject` with an optional message (`permission/index.ts`, source).
- `tool.execute.before` can mutate `output.args` or throw to block (docs example "Do not read .env files").

### A3. Model-evaluated hooks

**Claude Code: yes (`prompt` and `agent` hooks).**

- Events supporting all five types: PermissionDenied, PostToolBatch, PostToolUse, PostToolUseFailure, PreToolUse, Stop, SubagentStop, TaskCompleted, TaskCreated, TeammateIdle, UserPromptExpansion, UserPromptSubmit. PermissionRequest supports `prompt` but not `agent`. Not available on SessionStart and Setup ("command and mcp_tool hooks" only), nor on Notification, PreCompact, SubagentStart, Elicitation and other context-only events ([hooks reference](https://code.claude.com/docs/en/hooks), "Prompt-based hooks").
- Default model: prompt hooks send the input "to a Claude model, by default the one Claude Code uses for background functionality". That model is the one `ANTHROPIC_DEFAULT_HAIKU_MODEL` sets: "Model ID that the `haiku` alias resolves to, also used for background functionality" ([env vars](https://code.claude.com/docs/en/env-vars); `ANTHROPIC_SMALL_FAST_MODEL` is deprecated). On Amazon Bedrock, background tasks run on "the default Sonnet model or the primary model" unless that variable is set (same page). `model` per hook overrides the default.
- Output: `{ "ok": true | false, "reason": "…", "impossible": true | false }`. Effect of `ok: false` per event: Stop/SubagentStop continue the turn with `reason`; PreToolUse denies (turn ends unless `continueOnBlock: true`); UserPromptSubmit, UserPromptExpansion and PostToolBatch end the turn. Default timeouts: 30 s for prompt, 60 s for agent.
- Agent hooks: "After up to 50 turns, the subagent returns a structured `{ "ok": true/false }` decision"; "Agent hooks are experimental". The 2.1.287 changelog mentions a "structured-output format" for prompt-hook requests.
- Limit (inference from the schema): prompt and agent hooks can only gate. They cannot return `updatedInput`, `additionalContext` or a permission decision object. A decision model that *routes* (injects context, answers questions) has to sit behind a `command`, `http` or `mcp_tool` hook.
- Mods can call models directly: "`$.model.complete` sends one prompt to a model with your session's credentials … It has no conversation history" (example uses `model: 'haiku'`); `$.model.fork` asks over the current conversation; `$.model.classify` is listed without details ([mods API](https://code.claude.com/docs/en/plugins/mods/api)).
- Built-in model judges also exist: the auto-mode classifier ("a second model, the classifier, reviews actions instead of you", [permission modes](https://code.claude.com/docs/en/permission-modes)) and, since 2.1.287, the built-in mod `cc-plugin-you-should-know`, "a side agent that watches your back", disabled by default ([mods overview](https://code.claude.com/docs/en/plugins/mods/overview)).

**Codex CLI: no model hooks; a built-in reviewer agent for approvals.**

- `prompt` and `agent` hooks are skipped (A1).
- Auto-review: "If `approvals_reviewer = "auto_review"`, Codex routes that approval request to a separate reviewer agent instead of stopping for a person. The reviewer decides whether the action should run and returns a rationale." ([Auto-review](https://learn.chatgpt.com/docs/sandboxing/auto-review)). The policy can be replaced with `[auto_review].policy` or managed `guardian_policy_config`. A circuit breaker interrupts the turn after 3 consecutive denials or 10 within the last 50 reviews.
- Reviewer model (source, `model-provider/src/provider.rs`, `ext/guardian-reviewer/src/model.rs`, both 0.159.3 and 0.160.0): `DEFAULT_APPROVAL_REVIEW_PREFERRED_MODEL = "codex-auto-review"`, or `"gpt-5.6-luna"` under API-key auth. It uses low reasoning effort when the model supports it and falls back to the session model if the preferred one is not in the catalog.

**OpenCode: none built in; plugins call models themselves.**

- Through the SDK, a plugin can create a side session and request structured output: "You can request structured JSON output from the model by specifying an format with a JSON schema" (`format: { type: "json_schema", schema, retryCount }`, default 2 retries) ([SDK](https://opencode.ai/docs/sdk/)).
- `small_model` "configures a separate model for lightweight tasks like title generation" ([config](https://opencode.ai/docs/config/)). The `experimental.provider.small_model` hook can override it (source).

### A4. Pre-task hooks: inject, block, or start other work (for a "pre-task router")

**Claude Code**

- *UserPromptSubmit* receives `prompt`. It can add context (plain stdout or `additionalContext`, injected as a system reminder), block (`decision: "block"`; `reason` is shown to the user, "Not added to context"), or set `sessionTitle`. It "can't replace the prompt; it only injects `additionalContext` alongside it". The default timeout for command/http/mcp_tool is 30 s, and on timeout the output "is discarded" ([hooks reference](https://code.claude.com/docs/en/hooks)). Hook text is "capped at 10,000 characters"; beyond that Claude gets a file path plus a 2,000-character preview.
- *SessionStart* supports "Only `type: "command"` and `type: "mcp_tool"`". It returns `additionalContext`, `initialUserMessage` (`-p`), `sessionTitle`, `watchPaths`, and `reloadSkills`: "When `true`, Claude Code re-scans the skill and command directories after the SessionStart hooks complete, so skills the hook installed are available in the same session, starting with the first prompt". The docs' example `git pull`s a team skills repo into `~/.claude/skills/`. It does not receive the user's task.
- *UserPromptExpansion* covers typed `/skill` commands, which bypass PreToolUse.
- Starting other work: hooks "can't trigger `/` commands or tool calls" ([hooks guide](https://code.claude.com/docs/en/hooks-guide), Limitations). Documented substitutes:
  - Do the work inside the hook within its timeout and inject the result.
  - Use `async` or `asyncRewake` ("runs in the background and wakes Claude on exit code 2"; the hook's output reaches Claude as a system reminder).
  - Use a Stop hook `decision: "block"` to make Claude continue with `reason`.
  - Nudging Claude toward a research subagent via `additionalContext` is advisory only.
- Mods are the stronger router point. A `prompt.submit` hook can rewrite the prompt, add `context`, or `{ drop }` it. It can await `$.model.complete`, `$.http.fetch` or `$.process.run` (30 s default, up to 10 min) without that time counting toward its 10 s limit. `$.prompt.submit` starts a turn, `agent.offer` hides subagent types, `skill.prompt` rewrites a skill's text, and `prompt.section` can omit system-prompt sections ([mods events](https://code.claude.com/docs/en/plugins/mods/events), [reference](https://code.claude.com/docs/en/plugins/mods/reference)). `$.agent.spawn` is listed but undocumented.
- Changing the visible skills mid-session: skill folders are watched ("picks up the change within the current session", [skills](https://code.claude.com/docs/en/skills)). Whether a change made in UserPromptSubmit lands before that same prompt's model request is **not documented**.

**Codex CLI**

- *UserPromptSubmit*: "Plain text on `stdout` is added as extra developer context"; it can also return `additionalContext` or block with `decision: "block"` or exit 2. The prompt cannot be rewritten. The default hook timeout is 600 s ([Codex hooks](https://learn.chatgpt.com/docs/hooks)).
- *SessionStart* adds developer context (matcher `startup|resume|clear|compact`).
- *Stop* with `decision: "block"` "automatically creates a new continuation prompt that acts as a new user prompt, using your `reason` as that prompt text", which can chain follow-up work.
- No reload-skills flag exists; "Codex detects skill changes automatically. If an update doesn't appear, restart Codex." ([Build skills](https://learn.chatgpt.com/docs/build-skills)).

**OpenCode**

- `chat.message` receives the new user message with mutable `{ message, parts }`, so it can inject or rewrite parts (types; behaviour inferred).
- `experimental.chat.system.transform` runs per LLM request with `sessionID` and can rewrite the system array (source, `session/llm/request.ts`). The system prompt includes the `<available_skills>` block, so a plugin can filter skills per request (inference; the hook is experimental).
- `command.execute.before` covers slash commands. `tool.definition` rewrites tool descriptions and parameters.
- Starting other work: a plugin can call `client.session.create` / `session.prompt` (documented SDK) to run a research session with any configured provider, then inject the result.

**Portability note (inference).** Claude Code (`command`/`http`/`mcp_tool`) and Codex (`command`/`mcp_tool`) share the payload vocabulary: `hookSpecificOutput`, `permissionDecision`, `updatedInput`, `additionalContext`, `decision: "block"`. One decision service exposed as an MCP tool could therefore back both CLIs with thin config. OpenCode needs a JS plugin adapter.

### A5. What decides which skills and tools the model sees

**Claude Code: skills**

- "The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget … The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least" ([skills](https://code.claude.com/docs/en/skills)).
- `SLASH_COMMAND_TOOL_CHAR_BUDGET`: "The budget scales dynamically at 1% of the context window, with a fallback of 8,000 characters. Legacy name kept for backwards compatibility" ([env vars](https://code.claude.com/docs/en/env-vars)). Settings `skillListingBudgetFraction` and `skillListingMaxDescChars` exist; each entry's description plus `when_to_use` is capped at 1,536 characters.
- Other levers:
  - `disable-model-invocation: true` ("Description not in context").
  - `skillOverrides` (`on`, `name-only`, `user-invocable-only`, `off`; not applied to plugin skills).
  - `Skill(name)` deny rules.
  - `paths` globs (activate only when matching files are touched).
  - Nested `.claude/skills` loading lazily.
  - `/skill-doctor` reports per-skill cost and usage.

**Claude Code: tools**

- "Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them. Only tool names and server instructions load at session start" ([MCP](https://code.claude.com/docs/en/mcp)).
- `ENABLE_TOOL_SEARCH` accepts unset (default on), `true`, `auto` (load upfront below 10% of context), `auto:N`, or `false`. Tool search turns off when `ANTHROPIC_BASE_URL` is a non-first-party host. It needs Sonnet, Haiku or Opus 4.5 or later.
- Exemptions: `alwaysLoad: true` per server, or `_meta["anthropic/alwaysLoad"]` per tool. Changelog 2.1.287: "`alwaysLoad: false` … defer[s] all of that server's tools behind tool search".
- The Agent SDK page adds that deferral covers MCP tools "plus the built-in tools that load on demand. The SDK always loads core built-in tools such as Bash, Read, and Edit upfront". Up to five tools are loaded per search by default ([Agent SDK: tool search](https://code.claude.com/docs/en/agent-sdk/tool-search)).
- Mods can rewrite tool descriptions (`tool.describe`) and withhold subagents (`agent.offer`).

**Anthropic API tool search tool** ([docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool), read 2026-10-02; no beta header in the examples)

- Variants: `tool_search_tool_regex_20251119` and `tool_search_tool_bm25_20251119`. "You provide every tool definition in the `tools` array and set `defer_loading: true` on the tools that shouldn't load up front."
- The search covers tool names, descriptions, argument names and argument descriptions. It returns up to 5 tools by default (`limit` 1–10,000). "Maximum deferred tools: 10,000". Prompt caching is preserved.
- The insertion point for a decision model: "You can implement your own tool search logic (for example, using embeddings or semantic search) by returning `tool_reference` blocks from a custom tool."

**Codex CLI**

- Skills: "this list uses at most 2% of the model's context window, or 8,000 characters when the context window is unknown. If many skills are installed, Codex shortens skill descriptions first. For large skill sets, Codex may omit some skills from the initial list and show a warning." ([Build skills](https://learn.chatgpt.com/docs/build-skills)).
- `skills.max_context_tokens` (default 2%, capped at 10,000 tokens; [config reference](https://learn.chatgpt.com/docs/config-file/config-reference)) and `[[skills.config]] enabled = false` adjust this.
- `agents/openai.yaml` `policy.allow_implicit_invocation: false` hides the skill from the model-visible list (source: `ext/skills/src/provider/host.rs` calls `hidden_from_prompt()`). This is the equivalent of Claude Code's `disable-model-invocation`.
- **Shadow skill routing experiment** (source, `rust-v0.160.0`): feature `skill_search` ("Run cheap skill-search methods in shadow mode and emit experiment metrics", `Stage::Stable`, `default_enabled: true`).
  - It runs six selectors on every turn: weighted lexical, fielded BM25, character n-gram, multi-query lexical, RRF lexical+char, routing-card lexical.
  - The trait doc says they select "likely-relevant skills without changing the model-visible catalog" and must be "cheap enough to run in shadow mode on every turn".
  - Results go to the metrics `codex.skills.shadow_selection*`. A code comment reads "This shadow-selection experiment is temporary and should be removed after evaluation."
  - This shows OpenAI is measuring per-turn skill pre-selection, not yet acting on it. Vendor code, no published results.
- Tools: "tool_search is always enabled" and "MCP tools are always deferred when tool_search is available" (`features/src/lib.rs`, source). The condition is `model_info.supports_search_tool && namespace_tools_enabled` (`core/src/tools/spec_plan.rs`). Search is a local BM25 index with a default limit of 8 (`TOOL_SEARCH_DEFAULT_LIMIT`). The docs only say retired switches like `tool_search = false` "are rejected" (config reference). Per-server `enabled_tools` / `disabled_tools` ([MCP](https://learn.chatgpt.com/docs/extend/mcp)).

**OpenCode**

- Skills: every skill not denied, sorted, is listed with name, description and file location in the system prompt (`SystemPrompt.skills`, `Skill.fmt`, source). The `v1.18.34` source has no budget or truncation.
- Permission `skill` patterns: "deny | Skill hidden from agent, access rejected". With `tools: { skill: false }`, "the <available_skills> section is omitted entirely" ([skills](https://opencode.ai/docs/skills/)).
- Tools: no tool search. "When you use an MCP server, it adds to the context. This can quickly add up if you have a lot of tools." Tools are managed with `tools` globs, globally or per agent ([MCP servers](https://opencode.ai/docs/mcp-servers/)). Plugins can rewrite via `tool.definition` and `experimental.chat.system.transform`.

---

## B. Workstation-level shared skills directory

### B1. User-level locations and precedence

| | Claude Code | Codex CLI | OpenCode |
|---|---|---|---|
| User level | `~/.claude/skills/<name>/SKILL.md`; enterprise managed dir; plugins; claude.ai sync into `~/.claude/skills/synced/` | `$HOME/.agents/skills`; `/etc/codex/skills` (admin); bundled system skills | `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.agents/skills/` |
| Project level | `.claude/skills` from cwd up to repo root; nested dirs lazily; `--add-dir` | `.agents/skills` in each dir from cwd to repo root | `.opencode/skills`, `.claude/skills`, `.agents/skills` from cwd up to the git worktree |
| Undocumented or extra | `CLAUDE_CODE_PLUGIN_DIRS` (≥ 2.1.280) loads plugin dirs, whose skills are namespaced `/plugin:skill` | `$CODEX_HOME/skills`: "Deprecated user skills location … kept for backward compatibility"; project `.codex/skills` via the project config layer (source, `ext/skills/src/host_roots.rs`) | `skills.paths` ("Additional paths to skill folders") and `skills.urls` (e.g. `.well-known/skills/`), in the published `opencode.ai/config.json` schema but not on the docs pages |
| `~/.agents/skills` read? | No. Only `.claude/skills` paths are listed; the memory page says "Not read: … anything under a `.agents/` directory" | Yes | Yes |
| Symlinks | "a `<skill-name>` entry in the enterprise, personal, or project location can be a symlink to a directory elsewhere on disk" | "Codex supports symlinked skill folders and follows the symlink target" | Followed (`Glob.scan(..., symlink: true)`, source) |
| Same name at user and project level | "Enterprise over personal, and personal over project. With `deploy` in both `~/.claude/skills/` and the project's `.claude/skills/`, `/deploy` runs the personal one" | "If two skills share the same `name`, Codex doesn't merge them; both can appear in skill selectors." | Docs: "Ensure skill names are unique across all locations". Source: logs "duplicate skill name" and overwrites, but parsing runs with `concurrency: "unbounded"`, so which copy survives is not deterministic (inference) |

Sources: [Claude Code skills](https://code.claude.com/docs/en/skills), [memory](https://code.claude.com/docs/en/memory), [env vars](https://code.claude.com/docs/en/env-vars); [Codex Build skills](https://learn.chatgpt.com/docs/build-skills); [OpenCode skills](https://opencode.ai/docs/skills/), [config schema](https://opencode.ai/config.json), CLI env `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS` and `OPENCODE_DISABLE_EXTERNAL_SKILLS` (source).

**Contradiction (keep both).** The Agent Skills implementation guide says: "The universal convention across existing implementations: **project-level skills override user-level skills.**" It also calls `.agents/skills/` "a widely-adopted convention for cross-client skill sharing" ([adding skills support](https://agentskills.io/client-implementation/adding-skills-support), repo last commit 2026-08-09). Claude Code docs (2026-10) say the opposite: personal beats project. Codex shows both copies and OpenCode keeps an arbitrary one. The guide's "universal convention" does not hold for these three.

**Implication for a shared directory (inference).**

- `~/.agents/skills` is native for Codex and OpenCode. Claude Code needs one symlink per skill in `~/.claude/skills/`.
- OpenCode then sees each skill twice (`~/.claude/skills` and `~/.agents/skills`), which triggers duplicate warnings for identical content. `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1` avoids this.
- The Vercel `skills` CLI produces this layout by default, plus a third symlink in `~/.config/opencode/skills` (B3).
- Because Claude Code lets personal skills beat project skills, a workstation-wide skill silently shadows a same-named project skill in Claude Code only.

### B2. Per-tool frontmatter and extensions beyond the spec

- **Spec** ([agentskills.io/specification](https://agentskills.io/specification)): six fields: `name`, `description`, `license`, `compatibility`, `metadata` (string map), and `allowed-tools`, described as "Space-separated string of pre-approved tools the skill may use. (Experimental)".
- **Claude Code** accepts 20 fields: the 6 spec fields plus `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `disallowed-tools`, `model`, `effort`, `context` (`fork`), `agent`, `background`, `hooks`, `paths`, `shell`.
  - "Claude Code ignores a field it doesn't recognize without reporting an error."
  - For claude.ai uploads, the Skills API and `package_skill.py`, "packaging or upload fails with a hard error" on non-spec fields ([skills](https://code.claude.com/docs/en/skills)).
  - `allowed-tools` means a pre-approval for the invoking turn only.
  - Claude Code-only body features would reach other agents as literal text: `` !`cmd` `` dynamic injection, `$ARGUMENTS`/`$name`, `${CLAUDE_SKILL_DIR}` and similar substitutions.
- **Codex**: the SKILL.md parser reads only `name`, `description` and `metadata.short-description`; other keys are ignored (`codex-rs/skills/src/parser.rs`, source).
  - Codex-specific settings live in the sidecar `agents/openai.yaml`: `interface` (display name, icons, `default_prompt`), `policy.allow_implicit_invocation`, and `dependencies.tools` (MCP) ([Build skills](https://learn.chatgpt.com/docs/build-skills)).
  - Mapping: Claude Code `disable-model-invocation: true` corresponds to `allow_implicit_invocation: false`.
- **OpenCode**: "Only these fields are recognized: name (required), description (required), license (optional), compatibility (optional), metadata (optional, string-to-string map). Unknown frontmatter fields are ignored." So `allowed-tools`, `model` and `context: fork` are ignored ([skills](https://opencode.ai/docs/skills/)).
  - Per-skill access goes in `opencode.json` `permission.skill`.
  - The docs require `name` to match the folder and the regex `^[a-z0-9]+(-[a-z0-9]+)*$`, but the `v1.18.34` loader only checks that `name` is a string. `NameMismatchError` is declared but unused (source).
- **Conversion needed** for portable skills (inference from the above):
  - Keep frontmatter to the six spec fields, with `allowed-tools` treated as Claude-only.
  - Move Claude Code extensions (`context: fork`, `model`, `effort`, `hooks`, `paths`, invocation flags) into per-tool variants.
  - Generate `agents/openai.yaml` for Codex.
  - Avoid `!` injection and `$ARGUMENTS` in shared bodies.
  - rulesync models exactly this with per-tool sections: `claudecode:` (all Claude Code extensions), and `codexcli:` whose keys "are emitted to the agents/openai.yaml sidecar next to SKILL.md". The root `disable-model-invocation` maps to `policy.allow_implicit_invocation: false` (`docs/reference/file-formats.md`, rulesync `c7eaeac6`).
- **Contradiction (keep both).** The Vercel `skills` README compatibility table (2026-09-28) marks `allowed-tools` "Yes" for OpenCode and Codex. OpenCode docs (2026-10-02) list recognized fields without it, and the Codex 0.160.0 parser ignores it.

### B3. Tools that install or sync one skills source into several agents

| Tool | What it does | Copy or symlink | Agents | Maturity (2026-10-02) |
|---|---|---|---|---|
| Vercel `skills` CLI (`npx skills`; directory skills.sh) | `add` / `find` / `list` / `update` / `remove` / `init` / `use`, from GitHub, GitLab, any git URL, local paths or archives | Canonical copy in `./.agents/skills/<name>` or `~/.agents/skills/<name>` (`-g`), symlinked into each agent's dir. Interactive default "Symlink (Recommended)"; `--copy` available; copies when only one target dir, or when the symlink fails (source `src/add.ts`, `src/installer.ts`) | 79 `--agent` values (README table). Global paths: Claude Code `~/.claude/skills/`, OpenCode `~/.config/opencode/skills/`, Codex `~/.codex/skills/` (the location Codex marks deprecated; `gh skill` uses `~/.agents/skills`) | v1.7.0 (2026-09-17), 98 versions, MIT; 6,506,491 downloads/week. Vercel-era releases start at 1.0.1 (2026-01-17); the npm name dates from 2016. Anonymous telemetry on by default (`DISABLE_TELEMETRY`). skills.sh leaderboard shows `find-skills` at 3.7M installs (vendor telemetry, flagged). `add-skill` is deprecated: "Use 'npx skills add' instead" |
| `gh skill` (GitHub CLI) | `install` / `list` / `preview` / `publish` / `search` / `update`, version pinning to tag or SHA; "in preview and subject to change without notice" | Writes files (local installs: "copied (not symlinked)"); injects `metadata.github-repo`, `github-ref`, `github-tree-sha`, `github-path`, `github-pinned` into the spec's `metadata` map (`internal/skills/frontmatter/frontmatter.go`) | 48 hosts. Project scope (the default) shares `.agents/skills` for Copilot, Cursor, Codex, Gemini CLI, OpenCode and others; user scope is Claude Code `~/.claude/skills`, Codex `~/.agents/skills`, OpenCode `~/.config/opencode/skills` (`internal/skills/registry/registry.go`) | First present at tag v2.90.0 (commit 2026-04-16; absent at v2.89.0, 2026-03-26); current v2.102.0 (2026-09-29). Not on npm |
| `openskills` | `install`, then `sync` writes "the exact same `<available_skills>` XML" into AGENTS.md; agents load a skill with `npx openskills read <name>` | Copies (`cpSync(..., { dereference: true })`) | Any agent that reads AGENTS.md. Install dirs: `.claude/skills` (default), `.agent/skills` (singular, `--universal`; not the `.agents/skills` convention), `~/.claude/skills` (`--global`) | v1.5.0 (2026-01-17); last commit 2026-01-18 (dormant); Apache-2.0; 11,967 downloads/week |
| rulesync | Generates each tool's files from `.rulesync/` (rules, MCP, commands, subagents, skills, hooks, permissions, checks), with per-tool skill sections and a Codex sidecar; `--global` mode | Copies: symlinks in the source tree are followed and "the resolved file content is copied into the generated output" | 58 tool rows, 57 with skills, plus `AGENTS.md` and `AgentsSkills` standard targets. Global (🌏) skills for Claude Code (`.claude/skills`), Codex (`.agents/skills`) and OpenCode (`~/.config/opencode/skills`); path constants in `src/constants/*-paths.ts`, resolved under `~` in global mode (inference) | v25.0.0 (2026-10-01), MIT; 292,833 downloads/week; 9 major versions between 2026-09-21 (v17) and 2026-10-01 (v25). Pin the version |
| Others, npm metadata only (repos not reviewed) | skillkit 1.24.0 (2026-04-21, 228/week); agent-skills-cli 1.1.9 (2026-05-17, 297/week); ai-agent-skills 4.3.2 (2026-05-05, 291/week); skild 0.13.1 (2026-02-27, 113/week); dotagents 0.4.0 (2026-08-14, 23/week) | — | — | — |

Native alternatives:

- Claude Code: SessionStart `git pull` plus `reloadSkills` (A4); claude.ai skill sync into `~/.claude/skills/synced/` (≥ 2.1.273).
- Codex: `$skill-installer` for curated skills from openai/skills.
- OpenCode: `skills.paths` pointing at the shared directory (B1).

Sources: repos cloned 2026-10-02 (`vercel-labs/skills` `36947403`, `cli/cli` `fc4b137c`, `numman-ali/openskills` `57d933a4`, `dyoshikawa/rulesync` `c7eaeac6`); [gh skill manual](https://cli.github.com/manual/gh_skill), [gh skill install](https://cli.github.com/manual/gh_skill_install); npm registry `time` fields and `api.npmjs.org/downloads/point/last-week/<pkg>` (week 2026-09-24 to 2026-09-30). npm counts include automated and `npx` downloads, so read them as an upper bound on adoption.

---

## Not verified or not verifiable

- GitHub issues and release pages: blocked (403). No issue was read, including any about OpenCode's inert `permission.ask`.
- Mods `tool.call` answering AskUserQuestion: the output schema is not published; untested.
- Whether a Claude Code prompt hook's `ok: true` grants a PermissionRequest: not stated in the docs.
- Whether a skill added or removed during UserPromptSubmit is visible to the same request, in Claude Code or Codex: not documented.
- That Codex hooks cannot answer `request_user_input`, and OpenCode's non-deterministic duplicate resolution, both rest on source reading, not runs.
- Codex `0.150`–`0.158` and OpenCode `1.18.0`–`1.18.33` were not checked individually.
- Vendor claims flagged: skills.sh install counts (Vercel telemetry); "universal convention" in the Agent Skills guide; the Vercel README compatibility table.

## Proposed source-registry rows

Existing keys checked in `1-state-of-the-art/sources.md` (English version, read 2026-10-02). "Update" means: reuse the key and refresh its date or links.

| Key | Reference | Date | Type | Level |
|---|---|---|---|---|
| claudecode-hooks (update) | Anthropic — [Claude Code: hooks reference](https://code.claude.com/docs/en/hooks); [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide) | 2026-10 (v2.1.287) | Doc | C |
| claudecode-skills (update) | Anthropic — [Claude Code: skills](https://code.claude.com/docs/en/skills) | 2026-10 (v2.1.287) | Doc | C |
| claudecode-changelog (update) | Anthropic — [Claude Code changelog](https://code.claude.com/docs/en/changelog) | 2026-10-01 (v2.1.287) | Doc | C |
| claudecode-permissions (reuse) | Anthropic — [Claude Code: permission modes](https://code.claude.com/docs/en/permission-modes) | 2026-10 | Doc | C |
| claudecode-memory (reuse) | Anthropic — [Claude Code: how Claude remembers your project](https://code.claude.com/docs/en/memory) | 2026-10 | Doc | C |
| claudecode-mods (new) | Anthropic — Claude Code mods: [overview](https://code.claude.com/docs/en/plugins/mods/overview), [React to events](https://code.claude.com/docs/en/plugins/mods/events), [reference](https://code.claude.com/docs/en/plugins/mods/reference), [mods API](https://code.claude.com/docs/en/plugins/mods/api); [`mods/types/claude-code.d.ts`](https://github.com/anthropics/claude-code/tree/main/mods) (`52c76441`) | 2026-10-01 (v2.1.287) | Doc, source code | C |
| claudecode-mcp (new) | Anthropic — [Claude Code: MCP, tool search](https://code.claude.com/docs/en/mcp) | 2026-10 | Doc | C |
| claudecode-envvars (new) | Anthropic — Claude Code: [environment variables](https://code.claude.com/docs/en/env-vars); [model configuration](https://code.claude.com/docs/en/model-config) | 2026-10 | Doc | C |
| claudecode-agentsdk (new) | Anthropic — Agent SDK: [tool search](https://code.claude.com/docs/en/agent-sdk/tool-search); [approvals and user input](https://code.claude.com/docs/en/agent-sdk/user-input) | 2026-10 | Doc | C |
| anthropic-tool-search-doc (new) | Anthropic — [Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) | 2026-10 | Doc | C |
| codex-docs (reuse) | OpenAI — Codex: [Hooks](https://learn.chatgpt.com/docs/hooks), [Build skills](https://learn.chatgpt.com/docs/build-skills) (plus pages already listed) | 2026-10 | Doc | C |
| codex-config (reuse) | OpenAI — [Codex: Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference) | 2026-10 | Source code, doc | C |
| codex-auto-review (new) | OpenAI — [Codex: Auto-review](https://learn.chatgpt.com/docs/sandboxing/auto-review) | 2026-10 | Doc | C |
| codex-app-server (new) | OpenAI — [Codex App Server](https://learn.chatgpt.com/docs/app-server); [Codex: MCP](https://learn.chatgpt.com/docs/extend/mcp) | 2026-10 | Doc | C |
| codex-source (new) | OpenAI — [openai/codex](https://github.com/openai/codex) at tag `rust-v0.160.0` (`a956835d`): `hooks/src/engine/discovery.rs`, `core/src/tools/handlers/request_user_input*.rs`, `core/src/tools/spec_plan.rs`, `features/src/lib.rs`, `ext/skills/src/{host_roots.rs,dynamic_skill_selector.rs,shadow_selection_experiment/}`, `skills/src/parser.rs`, `model-provider/src/provider.rs` | 2026-10-01 (0.160.0); 0.159.3 also checked | Source code | C |
| opencode-docs (update) | OpenCode — [Plugins](https://opencode.ai/docs/plugins/), [Agent Skills](https://opencode.ai/docs/skills/) (plus pages already listed) | 2026-10 (v1.18.34) | Doc | C |
| opencode-permissions (reuse) | OpenCode — [Permissions](https://opencode.ai/docs/permissions) | 2026-10 | Doc | C |
| opencode-tools (new) | OpenCode — [Tools](https://opencode.ai/docs/tools/) (`question`); [MCP servers](https://opencode.ai/docs/mcp-servers/) | 2026-10 | Doc | C |
| opencode-config (new) | OpenCode — [Config](https://opencode.ai/docs/config/); [config.json schema](https://opencode.ai/config.json) | 2026-10 | Doc | C |
| opencode-sdk-server (new) | OpenCode — [SDK](https://opencode.ai/docs/sdk/); [Server](https://opencode.ai/docs/server/) | 2026-10 | Doc | C |
| opencode-source (new) | Anomaly — [sst/opencode](https://github.com/sst/opencode) at tag `v1.18.34` (`aec0b9a6`): `packages/plugin/src/index.ts`, `packages/opencode/src/{permission,question,skill}/index.ts`, `session/system.ts`, `session/llm/request.ts`, `server/routes/instance/httpapi/groups/question.ts` | 2026-09-30 (v1.18.34) | Source code | C |
| agentskills-spec (update) | Agent Skills — [Specification](https://agentskills.io/specification); [Client Showcase](https://agentskills.io/clients); [Adding skills support](https://agentskills.io/client-implementation/adding-skills-support) | 2026-10 (repo 2026-08-09) | Spec | C |
| vercel-skills (new) | Vercel — [skills CLI](https://github.com/vercel-labs/skills) ([npm](https://www.npmjs.com/package/skills)); [skills.sh](https://skills.sh/) directory (install counts are vendor telemetry) | 2026-09-17 (v1.7.0) | Vendor repository | C |
| gh-skill (new) | GitHub — [gh skill](https://cli.github.com/manual/gh_skill), [gh skill install](https://cli.github.com/manual/gh_skill_install); [cli/cli](https://github.com/cli/cli) `internal/skills` (preview) | 2026-09-29 (v2.102.0) | Doc, source code | C |
| openskills (new) | N. Ali — [openskills](https://github.com/numman-ali/openskills) ([npm](https://www.npmjs.com/package/openskills)) | 2026-01-17 (v1.5.0) | Repository | D |
| rulesync (update) | [rulesync](https://github.com/dyoshikawa/rulesync) ([npm](https://www.npmjs.com/package/rulesync)) | 2026-10-01 (v25.0.0) | Repository | D |
