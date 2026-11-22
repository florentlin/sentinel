# RQ3 — Portability

Reviewed 2026-11-22. [Source review, version pins and search log](notes/2026-11-22/rq3.md) · [Native memory controls](rq1-memory.md#native-memory-and-overlay-replacement) · [Model timeline](models.md)

Keep the project instructions, skill bodies, source records and acceptance examples in versioned files. For each required behavior, record which host discovers the file, which text enters context, what it can invoke, and how the host authorizes it. A shared file format makes content portable. It takes a separate check to establish that two hosts used it in the same way.

## Instructions and extension points

| Host | What to carry across and what the host decides |
|---|---|
| Claude Code | From v2.1.277 it can load `AGENTS.md` directly when there is no competing repository `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the applicable working-directory/ancestor chain. Managed and home-level Claude instructions have distinct rules. The documented reader exceptions include certain upgrade and provider configurations. A directly loaded file does not emit `InstructionsLoaded`. Sentinel's `CLAUDE.md` imports the shared file explicitly. Hooks, permissions and SDK operations have their own contracts. [claudecode-memory, claudecode-hooks, claudecode-agentsdk — C] |
| Codex | Use `AGENTS.md` with the applicable path hierarchy and size limits. Skills and hooks have host-specific discovery and execution rules. In app-server v0.170.0 a host can select a model on the next `turn/start`. An active `turn/steer` cannot change it. Protect permissions independently of routing. [codex-docs, codex-app-server — C] |
| OpenCode | Supports project instructions, skills and extensions. Its model/provider configuration and native plugin events are a separate adapter. Pin the major version before copying settings from a live guide. [opencode-docs — C] |
| Hermes Agent | Provides project context files and a skill library. Profiles, plugin middleware and auxiliary model routing are separate configuration. A plugin may change an eligible outgoing model request under the documented middleware contract. Record the active profile, enabled plugins and destinations. [nous-2026-hermes-portability, nous-2026-hermes-middleware, nous-2026-hermes-providers — C] |
| DeepSeek Harness | Its pinned repository documents base instruction discovery, `.agents/skills`, configurable memory and a headless profile. A minimal SDK host can omit project context. Select the ordinary full profile and record enabled providers and plugins. The project assigns DeepSeek models to this vendor harness as an experimental choice. [deepseek-harness-portability — C] |

A common MCP service can expose the same underlying tool. Server registration, credentials, allowed actions, lifecycle hooks, skill discovery and delegation still require per-host configuration and a check of the effective result. Report unsupported required behaviors individually. [Judge interfaces](rq2-judge.md#what-can-switch-the-model-during-a-session) · [Skill lifecycle](rq7-external-skills.md) · [Security](security.md)

## Holding a batch configuration still

| Host | Pinning and update controls |
|---|---|
| Claude Code | Record the installed binary and installation channel. Install the numeric version. For the native CLI, `DISABLE_AUTOUPDATER=1` stops background updates and `DISABLE_UPDATES=1` also blocks manual CLI updates. Manage any package-manager upgrades separately. Verify the binary version before each episode. [claudecode-update-controls — C] |
| Codex CLI | The v0.170.0 installer can pin an exact release, clearing latest-channel tracking. `check_for_update_on_startup=false` suppresses the CLI's startup check. A separately managed app-server daemon can update independently, and an explicit daemon update clears its pin. Record and check both when used. [codex-release-controls — C] |
| OpenCode | On v2.3.2 set global `update: "disable"`. A project value is ignored. The earlier 1.x line used `autoupdate: false`. Record the specific executable and package as well. [opencode-docs — C] |
| Hermes | Install from a fixed commit or use an image digest. On v0.23.3 `updates.check=false` hides availability checks. An image-managed installation prevents CLI self-update, while replacement of the image remains a deployment decision. [nous-2026-hermes-updates — C] |
| DeepSeek Harness | Pin CLI package, native package, dependencies and profile/plugin revisions. A launcher fetching the latest package can change the executable at startup. The [source search](notes/2026-11-22/rq3.md) did not identify a single global freeze switch for the reviewed revision. [deepseek-harness-portability — C] |

A client pin does not freeze a server-side alias. Save the resolved model revision where exposed and report what can change between replays. [Model timeline](models.md)

## Which third harness to test

**Hermes is the first candidate for the owner's local option.** The published Inkling 2 Mini compatibility check makes a local pilot plausible. Its effective context, tool loop, external calls, acceptance and cold/warm time need verification on the intended hardware. OpenCode is a useful second candidate for comparing hosted providers. DeepSeek Harness is a candidate for a DeepSeek-native arm. First run the *same* small fixture through each candidate's normal entry point. Observe which instructions loaded, the named skill and an automatic selection, memory read/write isolation, a tool result used on the next turn and denial of an unauthorized action. Record setup and maintenance time. [Local configuration and admission checks](models.md#2026-11-20--inkling-2-mini)

Arjmandi's 80-task native-versus-neutral comparison found a −1.25 percentage-point native difference for Opus 4.8 (95% task-bootstrap interval −10.0 to +7.5) and +1.25 for GPT-5.5 (−4.4 to +6.9). The Opus result changed sign between the repository and contest subsets. These intervals permit differences that could matter to an owner. Compare an overlay against its ordinary-files reference *within* the same harness before interpreting a whole-stack difference. [arjmandi-2026-harness — B]

A published context benchmark already exercises root and nested instructions, skills, MCP, resumption, compaction and cross-host handoff. Its 2026-08-09 release records 12 one-trial results with Claude Code 2.1.226 and Codex 0.147.0 using different models. Reuse the idea of observable checks and verify current versions. Its results predate Claude Code's direct `AGENTS.md` reader and do not measure owner acceptance or upkeep. [nuttall-2026-context-bench — B]

## Chat apps and account memory

A script can reach each product through more than one route. Record **where the response came from, what history it could read, what it saved, and which project or account owned that state**.

| Route | What the published interface establishes |
|---|---|
| Claude on iOS and Desktop | The iOS **Ask Claude** App Intent can be used in a shortcut and pass a reply to the next action. A Claude Desktop link can open a project or chat and prefill a new message, but the user sends it. Neither interface alone establishes which personal or project memories a scripted conversation reads and updates. [anthropic-claude-app-automation — C] |
| ChatGPT through Apple or Sign in with ChatGPT | An Apple shortcut can send a request to the ChatGPT extension model. Signing in can save conversations in ChatGPT history. OpenAI's separate token-sharing API preview requires caller-supplied conversation history and `store:false`. App history, API turns and the native memory store have distinct controls. [apple-shortcuts-model, openai-apple-chat, openai-api-conversation-state, openai-chatgpt-memory — C] |

For a future app-memory comparison, use an isolated account/project and a harmless fact added in a previous session. Check recall on a new session, the scope boundary, delayed writes and behavior after correction/deletion in a third session. If the scripted route exposes only a model answer, label it as such and keep the memory outcome unresolved. [RQ1 memory controls](rq1-memory.md#native-memory-and-overlay-replacement)
