# Tools

Selection relevant to the project, as of 2026-09-24. The full catalog, with its sources, is in the [research notes](notes/2026-09-23/tools-ecosystem.md); the 2026-09-24 verifications are in the [verification note](notes/2026-09-24/check-a8-tools.md).

**Relevance:** ★★★ to test in the POC · ★★ option · ★ to watch · ✗ to avoid.

## Coding agents

| Tool | License | Status 2026-09 | Relevance | Note |
|---|---|---|---|---|
| Claude Code | Proprietary | Very active (v2.1.281, 2026-09-23) | ★★★ | Richest ecosystem: skills, plugins, OTel. Claude models only |
| Codex CLI | Apache-2.0 | Very active (0.156.1) | ★★★ | Origin of `AGENTS.md`. Responses protocol only (OpenAI, Bedrock, Ollama, LM Studio). GPT-6 available |
| OpenCode | MIT | Very active (1.18.32) | ★★★ | More than 75 providers, including local models. No OS sandbox, public session sharing possible |
| Copilot CLI | Proprietary | Available since 2026-02-25 | ★★ | For clients on GitHub |
| Cline, Kilo Code | Apache-2.0 / MIT | Active | ★★ | In the IDE, multi-model |
| Goose | Apache-2.0 | Active, governed by the AAIF | ★★ | Neutral governance |
| OpenHands | MIT | Active | ★★ | Self-hostable platform; drives other agents via ACP |
| Pi | MIT | Active | ★★ | Minimal base for an in-house harness |
| Antigravity CLI, Grok Build, DeepSeek Harness | Proprietary / Apache-2.0 / MIT | New (2026); DeepSeek Harness in preview | ★ | Model vendors' harnesses |
| Roo Code | Apache-2.0 | Shut down (2026-05-15) | ✗ | To migrate (community fork: Zoo Code) |
| Aider | Apache-2.0 | One patch (2026-02); no minor release since 2025-08 | ✗ | Stagnant |
| Gemini CLI (consumer accounts) | Apache-2.0 | No longer served since 2026-06-18 | ✗ | Replaced by Antigravity CLI, proprietary; still served for enterprise licenses and paid API keys |

## Methods and overlays

| Tool | Principle | License | Relevance | Known limitation |
|---|---|---|---|---|
| OmO (oh-my-openagent) | Multi-model orchestration, routing by category | SUL-1.0 (non-OSI) | ★★★ as a case study | Drifts with GPT-5.6 ([A6](a6-durability.md)) |
| BMAD-METHOD | Agile roles, modules, adaptive ceremony | MIT | ★★ | 80,000 to 100,000 tokens per step reported (2026-01, before the v6.11 slimming) |
| Spec Kit | Specs first, presets and bundles | MIT | ★★ | Verbose; `lean` preset for small tasks since 2026-04 |
| OpenSpec | Lightweight specs, start from what exists | MIT | ★★ | No evaluation |
| Superpowers | Discipline through skills (TDD, review) | MIT | ★★ | Internal evaluations only |
| Compound Engineering | Capitalize at each cycle; rule packs shared across repositories (experimental) | MIT | ★★ | — |
| Beads | Task graph with dependencies and reservations | MIT | ★★ | Backed by Dolt (embedded by default) |
| Gas Town | Multi-agent workspace | MIT | ★ | Heavy prerequisites (Go, Beads, tmux), except via Docker |
| Ralph loop | Fresh-context iterations, state in git | MIT | ★★ | Requires tests to avoid accumulating errors |
| Task Master, ccpm | PRD to tasks; GitHub issues and worktrees | MIT + Commons Clause / MIT | ★ | Restrictive license (Task Master, no release since 2026-03) |
| SuperClaude | Behavioral instructions for Claude Code | MIT | ✗ | Claude Code only; in v4.0, 32% of context consumed up front, mostly by its MCP tools (reported 2025-08); v4.3 no longer loads its rule files |

## Parallel orchestration

| Tool | Relevance | Note |
|---|---|---|
| Native subagents and worktrees | ★★★ | Stable primitives in each tool |
| Agent teams (Claude Code) | ★ | Experimental; cost linear in the number of agents |
| container-use (Dagger) | ★★ | One container and one branch per agent, via MCP; experimental |
| Omnigent, qm | ★ | Layers over several harnesses, appeared in June and July 2026 |
| Vibe Kanban | ✗ | Vendor shut down (2026-04-10); community maintenance |

## Frameworks (direct API)

| Tool | License | Relevance | Note |
|---|---|---|---|
| Pydantic AI | MIT | ★★★ | Multi-provider, evaluations, OTel; supports Jev |
| Claude Agent SDK | Python: MIT; TypeScript: proprietary. Use governed by Anthropic's commercial terms | ★★ | Claude Code's engine as a library |
| OpenAI Agents SDK | MIT | ★★ | Non-OpenAI adapters (Any-LLM, LiteLLM) still in beta |
| LangGraph / Deep Agents | MIT | ★★ | Durable graphs, human approval |
| DSPy + GEPA | MIT | ★★ | Optimization of a prompt or skill for each model |
| LiteLLM | MIT (excluding `enterprise/`) | ★★ | Gateway (keys, budgets, logs) |

## Knowledge and memory

| Tool | License | Relevance | Note |
|---|---|---|---|
| Graphiti (Zep) | Apache-2.0 | ★★ | Temporal graph, invalidation without deletion; dated retroactive import (defects reported in 2026-05 fixed) |
| Basic Memory | AGPL-3.0 | ★ | Local Markdown, MCP server |
| Letta (letta-code) | Apache-2.0 | ★ | Memory in versioned files |
| mem0, Cognee | Apache-2.0 | ★ | Disputed benchmark scores |
| claude-mem | Apache-2.0 | ✗ | Installation offers a hosted service (can be disabled), problematic for client data |

## Document and meeting ingestion

| Tool | License | Relevance | Note |
|---|---|---|---|
| Docling | MIT | ★★★ | Local; reads PDF, Office, emails (EML, MSG); page and block anchors |
| MarkItDown | MIT | ★★ | Lightweight, low fidelity |
| MinerU | Apache-2.0 + conditions | ★★ | Very good on PDF; attribution required for an online service, commercial license beyond a size threshold |
| Mistral OCR 4 | Proprietary | ★★ | API or self-hosting (one container); per-word confidence |
| Granola, Notion, Google Meet | Proprietary | ★★ | Meeting notes queryable via MCP (Meet: through the Workspace MCP servers, in preview); to be treated as a low-authority source |

## Decision, routing, structured outputs

| Tool | License | Relevance | Note |
|---|---|---|---|
| Jev (TypeSafe AI) | Closed service | ★★★ | Zero-shot classifier on text only, $0.042 per million input tokens; hosted in the United States only ([A5](a5-model-adaptation.md)) |
| Laya, kev, Nimble | Apache-2.0 (Nimble's code has no declared license) | ★★★ | Same API as Jev (`POST /v1/systemone`), local execution |
| SemIf, poorjev | MIT | ★★ | Same pattern (typed questions, probabilities), own interface |
| SetFit, GLiClass | Open | ★★ | Lightweight classifiers |
| XGrammar, Outlines, Instructor, BAML | Open | ★★ | Guarantee the form of the output, not its calibration |
| RouteLLM, Not Diamond, Plano | Various | ★ | 2024 gains not replicated |

## Cross-tool synchronization

| Tool | Relevance | Note |
|---|---|---|
| Native imports (`/import` in Claude Code and Codex) | ★★★ | Sufficient for instructions; one-off copies, MCP and skills included; Claude Code's is unavailable with third-party providers |
| rulesync | ★★ | About 50 targets, including hooks and permissions; pin the version (18 major versions in a year; v18.0.0 on 2026-09-24) |
| ruler | ★ | Simpler |

## Observability and evaluation

| Tool | License | Relevance | Note |
|---|---|---|---|
| Claude Code OTel | — | ★★★ | Costs attributed per skill and per agent; custom agent and third-party plugin names masked |
| ccusage | MIT | ★★★ | 18 CLIs, from local logs; estimated costs |
| Harbor | Apache-2.0 | ★★★ | Evaluates CLI agents in sandboxes |
| Inspect (UK AISI) | MIT | ★★ | More than 200 evaluations announced, 171 in the catalog |
| Langfuse | MIT (excluding `ee/`) | ★★ | Self-hostable; owned by ClickHouse since 2026-01 |
| OpenLIT, Phoenix | Apache-2.0 / ELv2 | ★★ | OTel backends |
| promptfoo | MIT | ★ | Owned by OpenAI |

## Licenses to watch

These licenses are problematic mainly if the agency redistributes or hosts the tool for a client [LEGAL]:

- AGPL: Warp, Claude Squad, Basic Memory;
- FSL: Crush;
- SUL-1.0: OmO;
- Commons Clause: Task Master;
- ELv2: Phoenix;
- Apache-2.0 with conditions: MinerU.
