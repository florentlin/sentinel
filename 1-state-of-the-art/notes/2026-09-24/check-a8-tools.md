# Verification A8 — Base and specialization, and tool catalog (2026-09-24)

*Review, in the primary sources, of the claims in [a8-base-and-specialization.md](../../a8-base-and-specialization.md) and [tools.md](../../tools.md) (research notes: [tools-ecosystem](../2026-09-23/tools-ecosystem.md)). Open network: repositories read in clones made on 2026-09-24 (github.com web, issues and API remain inaccessible), npm and PyPI registries (versions, dates, licenses, package contents), official docs, arXiv and OpenReview; openai.com read via r.jina.ai.*

**Summary: 108 claims checked — 72 confirmed, 11 corrected, 20 qualified, 0 refuted, 5 unverifiable**, plus 2 additions. Main corrections: Gloaguen figures (v2), BMAD on 48 platforms, Spec Kit lightweight paths, Agent OS profiles, cross-project capitalization, Claude Agent SDK license, Aider, Graphiti, rulesync.

## A8

| Key or tool | URL read | Verdict | Detail |
|---|---|---|---|
| agent-os (C1, taxonomy) | [Profiles doc](https://buildermethods.com/agent-os/profiles); [repository](https://github.com/buildermethods/agent-os): `config.yml`, `profiles/` | qualified | Profiles intended "for different project types, clients, or contexts", but only one shipped (`default`, a `tech-stack.md` file). No taxonomy provided. |
| bmad (C1, taxonomy) | [modules](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/fr/reference/modules.md); `skills/bmad-prd/customize.toml` | qualified | Game Dev Studio: "more than 21 types of games", in a single domain. The PRD adapts "to the product, project type, and domain", with no list of types. |
| claudecode-memory (C1, hierarchical instructions) | [memory](https://code.claude.com/docs/en/memory) | confirmed | `CLAUDE.md` files per directory, loaded at launch or on demand; `AGENTS.md` read. |
| speckit (C1, constitution, governance presets) | [repository](https://github.com/github/spec-kit): `presets/catalog.json`, `presets/catalog.community.json` | qualified | `constitution.md` confirmed. Official presets: 2 (Lean Workflow, Constitution Template Sync). The governance presets cited (Secure Development Assurance, OpenUP, Autonomous Run) are among the 39 community presets. |
| speckit (C1–C2, per-role bundles) | `README.md`, `bundles/catalog*.json` | confirmed | "Extensions add capabilities, presets adapt existing behavior, workflows automate steps, and bundles package a role-based setup. Use project-local overrides…". Bundles: 2 official (Guided Bug Fix, Idea Assessment Pipeline), 2 community. Version 1.0.11 (2026-09-24). |
| bmad (C1–C2, modules) | [modules](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/fr/reference/modules.md); `CHANGELOG.md` | confirmed | Builder, Creative Intelligence Suite, Game Dev Studio, Test Architect; bmad-loop (v6.10, 2026-07-03). |
| agent-os (C1–C2, stack profiles) | [Profiles doc](https://buildermethods.com/agent-os/profiles); `CHANGELOG.md` | qualified | A profile = Markdown standards files, with inheritance ("child profiles override specific standards") and `sync-to-profile.sh` (project → profile). Patterns: "By tech stack", "By client", "By context". v3.0 of 2026-01-20. |
| bmad (C1–C2, personas) | `skills/bmad-agent-architect/customize.toml` | confirmed | "Winston… is the hardcoded identity of this agent. Customize the persona and menu below to shape behavior without changing who the agent is." |
| claudecode-plugins (C1, skills) | [plugins](https://code.claude.com/docs/en/plugins) | confirmed | Skills, agents, hooks, MCP, LSP in a versioned plugin. |
| archon (C1–C2) | [repository](https://github.com/coleam00/Archon): `README.md` | confirmed | "Same-named workflow files in your repo override bundled defaults." `.archon/workflows/<pack>/<workflow>/`; 19 default workflows; MIT; 0.10.1. |
| bmad (C1, ceremony) | `CHANGELOG.md` | confirmed | See C5. |
| omo (C1, per-role routing) | [repository](https://github.com/code-yeongyu/oh-my-openagent): `README.md` | confirmed | Categories `visual-engineering`, `deep`, `quick`, `ultrabrain`, each tied to a model. BMAD v6.11: `implementation_handoff` sends the implementation to another model or CLI. |
| beads, ralph, compound-engineering (C1, memory) | READMEs | confirmed | `bd ready` / `--claim`; `progress.txt`; `docs/solutions/`. |
| compound-engineering, superpowers (C1, multi-harness) | READMEs | confirmed | Compound Engineering: "runs on 14 agent hosts", 36 skills. |
| claudecode-plugins (C2, `claude plugin eval`) | [plugin-evals](https://code.claude.com/docs/en/plugin-evals); [plugins-reference](https://code.claude.com/docs/en/plugins-reference); [whats-new](https://code.claude.com/docs/en/whats-new) | confirmed | Week 37 (2026-09-07 to 11, v2.1.263–269); requires v2.1.269. By default, 3 trials per case with the plugin and 3 without; Δ = with − without. |
| compound-engineering (C2, packs) | [Compound Packs](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/guides/packs.md) | (addition) | "Experimental". Markdown rules (`title`, `applies_when`) read by planning and review, cited at each use; local or pinned git repositories, shared across repositories. "A pack is not a skill… a pack is something CE must know." Present in 3.28.2 (2026-09-22). |
| (C3, convergence) | BMAD `CHANGELOG.md` v6.11; [ccpm](https://github.com/automazeio/ccpm) | confirmed | BMAD `bmad-project-context` writes a verified block into `AGENTS.md`; ccpm is an Agent Skill. |
| superpowers (C3, 15) | `README.md`, `RELEASE-NOTES.md` | confirmed | 15 harnesses (16 installation sections: Codex App and Codex CLI separate). v6.4.1 of 2026-09-18. |
| bmad (C3, 42) | [npm bmad-method 6.12.0](https://registry.npmjs.org/bmad-method), `tools/installer/ide/platform-codes.yaml` | corrected | 48 platforms, none suspended (including Roo Code and Windsurf). |
| openspec (C3, 30+) | `README.md`, `docs/supported-tools.md`; [npm](https://registry.npmjs.org/@fission-ai%2Fopenspec) | confirmed | "we support 30+ tools"; 39 named tools plus a shared `.agents` target. 1.13.2 (2026-09-23), MIT. |
| (C4, four axes) | [Profiles doc](https://buildermethods.com/agent-os/profiles) | qualified | Inference maintained; Agent OS adds the client as a profile axis. |
| speckit-issues #75 (C5, "illusion of work") | — | unverifiable | GitHub issue inaccessible; the title appears only in a search engine result. Replaced by Böckeler, verified. |
| speckit-issues #1174 (C5, no lightweight path) | `CHANGELOG.md`, `presets/lean/README.md` | corrected | Outdated. `lean` preset built in since 0.6.1 (2026-04-10): "without the ceremony of the full templates". Community extension TinySpec (2026-04-10). Official bug-fix bundle (1.0.9, 2026-09-21). |
| speckit-issues #1191, #916 (C5, spec evolution) | [evolving-specs](https://github.com/github/spec-kit/blob/main/docs/guides/evolving-specs.md) | qualified | Issues unreadable; a guide "Evolving Specs in Existing Projects" (flow-forward, living spec) now exists. |
| boeckeler-2025-sdd (C5, Spec Kit) | [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | confirmed | 2025-10-15; tools tried in 2025-09. "spec-kit created a LOT of markdown files… very verbose and tedious to review"; "in the same time… I could have implemented the feature with “plain” AI-assisted coding". |
| boeckeler-2025-sdd (C5, Kiro) | same | confirmed | "turned this small bug into 4 “user stories” with a total of 16 acceptance criteria". The key pointed to an HN discussion: URL to be corrected. |
| openspec (C5) | `README.md` | confirmed | "built for brownfield not just greenfield", "lightweight spec layer". Spec Kit "Thorough but heavyweight": vendor pitch. |
| bmad (C5, v6.12) | `CHANGELOG.md` | confirmed | v6.12.0 dated 2026-09-03 (npm: 2026-09-04 UTC). "Build decides how much ceremony a change needs after investigating it, not before. Simple changes now get a two-section spec…". |
| bmad (C6, developer) | [skills-and-agents](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/skills-and-agents.md) | confirmed | Amelia: `BD`, `QA`, `CR`, `SP`, `ER` (build, tests, code review, sprint, retrospective). Technical writer (Paige) removed in v6.11. |
| superpowers (C6) | `skills/` | confirmed | 15 skills, no persona: TDD, requesting and receiving review, `verification-before-completion`. |
| bmad (C6, value of checkpoints) | `CHANGELOG.md` v6.11 (#2675) | qualified | Inference now backed by an internal measurement: on Claude and Codex, the "cynical, jaded reviewer" persona "made no difference to residual-bug hit rate", unlike the requirement of at least ten findings. Vendor measurement. |
| compound-engineering (C7) | `README.md` | confirmed | "Each unit of engineering work should make subsequent units easier". `/ce-compound` writes to `docs/solutions/`, which is read back by `/ce-brainstorm` and `/ce-plan`. |
| ralph (C7) | `README.md`, `prompt.md` | confirmed | "After each iteration, Ralph updates the relevant AGENTS.md files with learnings"; the prompt restricts this to "genuinely reusable knowledge". Last commit 2026-02-01. |
| zhang-2026-ace (C7) | [arXiv 2510.04618](https://arxiv.org/abs/2510.04618); [OpenReview](https://openreview.net/forum?id=eC4ygDs02R) | confirmed | ICLR 2026, poster. "structured, incremental updates"; +10.6% (agents), +8.6% (finance). Curation by an LLM, guided by execution feedback. |
| gloaguen-2026-agentsmd (C7) | [arXiv 2602.11988](https://arxiv.org/abs/2602.11988) v1 and v2 (HTML) | corrected | v2 (2026-06-23): LLM-generated −0.5 point (SWE-bench) and −2 points (CTXbench), not significant (p = 0.87; 0.37), cost +20% and +23%. Written by developers: +2.4 points (p = 0.21), better than the generated ones (p = 0.038), cost up to +19%. "useful for specifying non-standard coding practices". v1: −3% and +4%. |
| agent-os, compound-engineering (C7, across projects) | Profiles doc; Compound Packs | qualified | The three examples of the finding are internal to a project. Across projects: `sync-to-profile.sh` (Agent OS v3) and Compound Packs (experimental). |
| superpowers, bmad (C8, evaluation) | `README.md` (`superpowers-evals`); `RELEASE-NOTES.md`; BMAD `CHANGELOG.md` | confirmed | No independent evaluation found. Internal measurements only: Superpowers skill evaluations, BMAD A/B tests. |
| (C8, agency specifics) | Profiles doc; `presets/catalog.community.json` | qualified | Agent OS suggests per-client profiles ("client-acme"); Spec Kit community presets "Fiction Book Writing", "Screenwriting", "Game Narrative Writing". Nothing on confidentiality. |
| gsd (C8) | [former repository](https://github.com/gsd-build/get-shit-done); [gsd-core](https://github.com/open-gsd/gsd-core); npm `get-shit-done-cc`, `@opengsd/gsd-core` | confirmed | Original README: "GSD Has Moved… continues as GSD Core" (last commit 2026-05-31). `get-shit-done-cc` deprecated (1.42.3, 2026-05-16); `@opengsd/gsd-core` created on 2026-05-30, 1.14.0 on 2026-09-14; history carried over from 2025-12-15. MIT. |
| roocode-shutdown (C8; key proposed by A3) | [repository](https://github.com/RooCodeInc/Roo-Code): `README.md` | confirmed | "The Roo Code Extension was shut down on May 15th" (2026); points to Zoo Code and Cline. Apache-2.0. |
| bloop-2026-shutdown (C8) | [Goodbye bloop](https://www.vibekanban.com/blog/shutdown); [repository](https://github.com/BloopAI/vibe-kanban) | qualified | 2026-04-10: vendor shut down; "The Vibe Kanban project will live on, open source and community maintained"; remote services removed after 30 days. npm 0.1.44 (2026-04-24); commits up to 2026-09-19. Apache-2.0. |

## Tools

| Key or tool | URL read | Verdict | Detail |
|---|---|---|---|
| Claude Code (version) | [npm](https://registry.npmjs.org/@anthropic-ai%2Fclaude-code) | corrected | `latest` 2.1.281 (2026-09-23); `next` 2.1.282 (2026-09-24); `stable` 2.1.273. 2.1.280 dates from 2026-09-22. |
| Claude Code (license, models) | npm ("SEE LICENSE IN README.md"); [llm-gateway](https://code.claude.com/docs/en/llm-gateway) | confirmed | Proprietary. "doesn't support routing Claude Code to non-Claude models through any gateway". |
| Codex CLI | [npm](https://registry.npmjs.org/@openai%2Fcodex); `LICENSE` | confirmed | 0.156.1 (2026-09-23), alpha 0.158.0; Apache-2.0. |
| Codex (AGENTS.md) | [LF, 2025-12-09](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) | confirmed | "Released by OpenAI in August 2025, AGENTS.md…". |
| Codex (Responses API) | `codex-rs/core/config.schema.json`; `codex-rs/model-provider-info/src/lib.rs` | confirmed | `WireApi` accepts only `responses`. Built-in providers: OpenAI, Amazon Bedrock, Ollama, LM Studio, all on Responses. |
| Codex (GPT-6) | [Codex models](https://developers.openai.com/codex/models) | confirmed | `gpt-6-sol` recommended; gpt-5.5 retired from Codex on 2026-10-14. |
| OpenCode | [npm](https://registry.npmjs.org/opencode-ai); docs `providers.mdx`, `share.mdx`, `permissions.mdx` (repository) | confirmed | 1.18.32 (2026-09-21), MIT. "75+ LLM providers and it supports running local models". Public share links ("publicly accessible to anyone with the link"), manual by default. No sandbox: allow/ask/deny rules only. |
| Copilot CLI | [GA changelog](https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/); [npm](https://registry.npmjs.org/@github%2Fcopilot) | confirmed | GA on 2026-02-25; 1.0.88 (2026-09-22); proprietary license (unmodified redistribution only). |
| Cline, Kilo Code | npm `cline`, `@kilocode/cli` | confirmed | 3.0.65 (2026-09-24), Apache-2.0; 7.7.9 (2026-09-23), MIT. |
| Goose | [repository](https://github.com/aaif-goose/goose) | confirmed | Apache-2.0; "goose is part of the Agentic AI Foundation (AAIF)". |
| OpenHands | [repository](https://github.com/OpenHands/OpenHands) | confirmed | MIT; "Run OpenHands, Claude Code, Codex, Gemini, or any ACP-compatible agent". |
| Pi | [repository](https://github.com/earendil-works/pi); npm `@earendil-works/pi-coding-agent` | confirmed | MIT; 0.87.1 (2026-09-22); "does not include a built-in permission system". |
| Antigravity CLI, Grok Build, DeepSeek Harness | [agy](https://github.com/google-antigravity/antigravity-cli); [grok-build](https://github.com/xai-org/grok-build); [deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | confirmed | agy: repository without source or license, 1.2.10 (2026-09-24). Grok Build: Apache-2.0, external contributions refused. DeepSeek Harness: MIT, "developer preview". |
| Aider | [PyPI aider-chat](https://pypi.org/pypi/aider-chat/json) | corrected | 0.86.0 (2025-08-09), 0.86.1 (2025-08-13), 0.86.2 (2026-02-12). No minor release since 2025-08. Apache-2.0. |
| Gemini CLI | [Google Developers Blog, 2026-05-19](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/); [npm](https://registry.npmjs.org/@google%2Fgemini-cli) | confirmed | "On June 18, 2026, Gemini CLI… will stop serving requests for Google AI Pro and Ultra, as well as those using it free of charge". Remains served via Code Assist Standard or Enterprise and paid API keys; 0.61.0 (2026-09-24). The npm README still advertises the free tier. |
| OmO (license) | `LICENSE.md` | confirmed | "Sustainable Use License" 1.0: "only for your own internal business purposes or for non-commercial or personal use". |
| OmO (GPT-5.6 drift) | commit `13a034b83`; `CHANGELOG.md` 5.0.0-beta.8 | confirmed | Commit of 2026-08-14: "GPT-5.6 made the dual high-accuracy review non-convergent… (34 rounds observed in #6128)"; 5.0.0-beta.8 (2026-08-17) caps the review loop at 5 rounds. The README now routes `ultrabrain` to GPT-6 Astra. |
| BMAD (license) | `LICENSE`; npm | confirmed | MIT. |
| BMAD (80,000 to 100,000 tokens) | — | unverifiable | Issue #1235 (2026-01), predating the move from 14 to 8 core skills (v6.11). |
| Spec Kit ("heavy") | see C5 | qualified | MIT; verbose according to Böckeler; `lean` preset since 2026-04-10. |
| OpenSpec | `LICENSE` | confirmed | MIT; no published evaluation. |
| Superpowers ("no evaluation") | `README.md`; `RELEASE-NOTES.md` | corrected | Internal evaluations of skill behavior (`superpowers-evals`). MIT. |
| Compound Engineering | `LICENSE`; `plugin.json` | confirmed | MIT; 3.28.2. |
| Beads | [repository](https://github.com/gastownhall/beads): `README.md` | qualified | MIT; dependencies, `bd ready`, `bd update --claim`. Dolt embedded in the process by default; Dolt server for multiple writers. npm `@beads/bd` 1.3.0 (2026-09-15). |
| Gas Town | [repository](https://github.com/gastownhall/gastown): `README.md` | confirmed | MIT. Go 1.26.2+, Beads 0.57.0+, sqlite3, ICU, tmux 3.0+; or Docker. Last commit 2026-07-23. |
| Ralph loop | `README.md` | confirmed | MIT; fresh context; "Ralph only works if there are feedback loops". |
| Task Master, ccpm | npm `task-master-ai`; [ccpm](https://github.com/automazeio/ccpm) | confirmed | "MIT WITH Commons-Clause", 0.43.1 (2026-03-31), nothing since. ccpm: MIT, Agent Skill, last commit 2026-03-18. |
| SuperClaude | `README.md`; PyPI | confirmed | MIT; 4.3.0 (2026-03-22); Claude Code only; v5 plugins: "No ETA". |
| SuperClaude (32% of context) | — | unverifiable | Issue #299 (2025-08). |
| Agent teams | [agent-teams](https://code.claude.com/docs/en/agent-teams) | confirmed | "experimental and disabled by default"; "Token costs scale linearly". |
| container-use | [repository](https://github.com/dagger/container-use) | confirmed | Apache-2.0; "stability-experimental"; one container and one branch per agent, MCP server. Last commit 2026-08-12. |
| Omnigent, qm | [omnigent](https://github.com/omnigent-ai/omnigent); [qm](https://github.com/yc-software/qm) | confirmed | Omnigent: Apache-2.0, "alpha", first commit 2026-06-13. qm: MIT, first commit 2026-07-29 ("Fresh repo history"). |
| Vibe Kanban | see C8 | qualified | Vendor shut down; community maintenance. |
| Pydantic AI | [PyPI pydantic-ai-slim 2.49.0](https://pypi.org/pypi/pydantic-ai-slim/json) (wheel) | confirmed | MIT; `TypeSafeProvider` "serves the Jev models", extra `typesafe`. |
| Claude Agent SDK | [PyPI claude-agent-sdk](https://pypi.org/pypi/claude-agent-sdk/json); npm `@anthropic-ai/claude-agent-sdk` (`LICENSE.md`) | corrected | Python: MIT classifier, but "Use of this SDK is governed by Anthropic's Commercial Terms of Service". TypeScript: "© Anthropic PBC. All rights reserved". |
| OpenAI Agents SDK | [models](https://openai.github.io/openai-agents-python/models/) | confirmed | "Any-LLM and LiteLLM as best-effort, beta adapter integrations". 0.22.3, MIT. |
| LangGraph, Deep Agents | PyPI | confirmed | MIT; langgraph 1.2.12, deepagents 0.7.18. |
| DSPy, GEPA | PyPI | confirmed | MIT; DSPy 3.3.1 (3.4.0b1 on 2026-09-11); GEPA 0.1.4. |
| LiteLLM | PyPI (wheel license) | qualified | MIT, except the `enterprise/` folder. |
| Graphiti (license, principle) | `LICENSE`; `graphiti_core/utils/maintenance/edge_operations.py` | confirmed | Apache-2.0; invalidation via `invalid_at` and `expired_at`. |
| Graphiti (retroactive import) | `mcp_server/src/graphiti_mcp_server.py` | corrected | Outdated: `add_memory` accepts `reference_time`; `delete_episode` calls `remove_episode`, which "cascades cleanup… unlike EpisodicNode.delete which would orphan them". graphiti-core 0.30.2. |
| Basic Memory | `LICENSE`; `README.md` | confirmed | AGPL-3.0; local Markdown, MCP; paid cloud offering in addition. |
| Letta Code | npm `@letta-ai/letta-code` | confirmed | Apache-2.0; MemFS: "All context… is tracked via git". |
| mem0, Cognee | PyPI | confirmed | Apache-2.0. |
| claude-mem | npm `claude-mem` 13.25.3 | corrected | Apache-2.0 license (missing from the catalog). The installer offers to connect to the hosted "claude-mem observer" (30-day trial); can be disabled (`--provider`, `CLAUDE_MEM_ONLINE_OPTIN=false`). |
| Docling | PyPI `docling-slim` 2.130.0, `docling-core` 2.98.0 | confirmed | MIT; `InputFormat.EMAIL: ["eml", "msg"]`; `ProvenanceItem`: `page_no`, `bbox`, `charspan`. |
| MarkItDown | [repository](https://github.com/microsoft/markitdown) | confirmed | MIT; "may not be the best option for high-fidelity document conversions". |
| MinerU | [LICENSE.md](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md) | qualified | Apache-2.0 plus conditions: commercial license beyond 100M monthly active users or $20M monthly revenue; attribution mandatory for any online service offered to third parties. |
| Mistral OCR 4 | [announcement, 2026-06-23](https://mistral.ai/news/ocr-4/) | confirmed | "single container for fully self-hosted deployments"; confidence "per-page and per-word"; $4 per 1,000 pages. |
| Mistral OCR 4 ("European API") | — | unverifiable | API location not verified. |
| Granola, Notion, Google Meet | [Granola MCP](https://docs.granola.ai/help-center/sharing/integrations/mcp); [Notion MCP](https://developers.notion.com/docs/mcp-supported-tools); [Workspace MCP](https://developers.google.com/workspace/guides/configure-mcp-servers) | qualified | Granola: official MCP. Notion: `notion-query-meeting-notes` (Business plan and Notion AI). Google: no Meet MCP server; Workspace servers (Docs, Drive…) are in "Developer Preview". |
| Jev | [models](https://docs.typesafe.ai/models.md); [privacy policy](https://typesafe.ai/legal/privacy-policy); [DPA](https://typesafe.ai/legal/data-processing) | confirmed | jev-1.13.0: $0.042 per million input tokens, free output; text only, 64K tokens per request. "The Services are hosted in the United States"; EU standard contractual clauses; ZDR for enterprises. |
| Laya, kev, SemIf | repository READMEs | qualified | Laya: `POST /v1/systemone`, "same… wire protocol as TypeSafe's hosted Jev API", Apache-2.0. kev: "The API matches TypeSafe's System One", Apache-2.0. SemIf: same principle, without this API, MIT. |
| Nimble, poorjev (carried over from A5) | [nimble](https://github.com/bespokelabsai/nimble): `deploy/smoke.py`; [PyPI poorjev](https://pypi.org/pypi/poorjev/json) | (addition) | Nimble: `POST /v1/systemone` server, no license file in the repository. poorjev: 0.1.0 (2026-09-20), MIT. Catalog reorganized by API. |
| SetFit, GLiClass | PyPI | confirmed | Apache-2.0. |
| XGrammar, Outlines, Instructor, BAML | PyPI | confirmed | Apache-2.0, Apache-2.0, MIT, Apache-2.0. |
| RouteLLM, Not Diamond, Plano | PyPI; `git ls-remote` | confirmed | RouteLLM 0.2.0 (2024-07-08), nothing since; notdiamond 1.7.0, Apache-2.0; katanemo/plano exists. |
| RouteLLM… ("gains not replicated") | — | unverifiable | Falls under A5, not re-verified here. |
| Native migrations | [commands](https://code.claude.com/docs/en/commands); `codex-rs/tui/src/slash_command.rs` | confirmed | Claude Code `/import [codex\|gemini\|cursor]` (v2.1.213+): instructions, MCP, commands, subagents, skills; "Not available on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry…". Codex `/import` from Claude Code. |
| rulesync | [npm](https://registry.npmjs.org/rulesync) (`time` field); `README.md` | corrected | 18.0.0 on 2026-09-24; 1.0.0 on 2025-09-16; 8 major versions between v9 (2026-06-25) and v16 (2026-07-29). 50 targets in the table, hooks and permissions columns. MIT. |
| ruler | npm `@intellectronica/ruler` | confirmed | MIT; 0.3.44 (2026-06-30). |
| Claude Code OTel | [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) | qualified | `skill.name`, `agent.name`, `plugin.name` on the cost counter; but user-defined agents → "custom" and third-party plugin skills → "third-party". Free-form labels via `OTEL_RESOURCE_ATTRIBUTES`. |
| ccusage | `README.md` | corrected | Exactly 18 sources (not "more than 18"); LiteLLM prices; MIT; 20.0.24 (2026-09-21). |
| Harbor | `LICENSE`; `README.md` | confirmed | Apache-2.0 (the catalog said "open source"); "Evaluate arbitrary agents like Claude Code, OpenHands, Codex CLI". |
| Inspect | [inspect.aisi.org.uk](https://inspect.aisi.org.uk/); [catalog](https://ukgovernmentbeis.github.io/inspect_evals/) | qualified | "over 200 pre-built evaluations"; the catalog lists 171 (129 internal, 42 external). MIT. |
| Langfuse | [Langfuse announcement](https://langfuse.com/blog/joining-clickhouse); [ClickHouse](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability); `LICENSE` | qualified | Acquisition announced on 2026-01-16; "no planned changes to licensing". MIT outside `ee/` folders. |
| OpenLIT, Phoenix | PyPI | confirmed | Apache-2.0; Elastic-2.0. |
| promptfoo | [openai.com](https://openai.com/index/openai-to-acquire-promptfoo/) (via r.jina.ai); `README.md` | confirmed | Announcement of 2026-03-09; README: "Promptfoo is now part of OpenAI… remains open source and MIT licensed". |
| Warp, Claude Squad, Crush | repositories' license files | confirmed | Warp: `LICENSE-AGPL` and `LICENSE-MIT`; Claude Squad: AGPL-3.0; Crush: FSL-1.1-MIT. |

## New sources

Lines proposed for [sources.md](../../sources.md) (replacements and additions).

| Key | Reference | Date | Type | Level |
|---|---|---|---|---|
| agent-os | Builder Methods — [Agent OS](https://github.com/buildermethods/agent-os); [doc: Profiles](https://buildermethods.com/agent-os/profiles) | 2026-01 (v3.0) | Repository, doc | D |
| archon | coleam00 — [Archon](https://github.com/coleam00/Archon) | 2026-09 (0.10.1) | Repository | D |
| bloop-2026-shutdown | L. Knight-Webb (bloop) — [Goodbye bloop](https://www.vibekanban.com/blog/shutdown) (Vibe Kanban) | 2026-04-10 | Vendor blog | C |
| bmad | [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) ([changelog](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)) | 2026-09-03 (v6.12.0) | Repository | D |
| boeckeler-2025-sdd | B. Böckeler (Thoughtworks) — [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | 2025-10-15 | Practitioner blog | D |
| claudecode-plugins | Anthropic — [Claude Code: plugins](https://code.claude.com/docs/en/plugins); [plugin evals](https://code.claude.com/docs/en/plugin-evals) | 2026-09 | Doc | C |
| compound-engineering | Every — [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin); [Compound Packs](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/guides/packs.md) (experimental) | 2026-09 (3.28.2) | Repository | D |
| gloaguen-2026-agentsmd | Gloaguen et al. (ETH Zürich) — [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | 2026-02 (v2: 2026-06-23) | Preprint | B |
| gsd | Open GSD — [GSD Core](https://github.com/open-gsd/gsd-core); [former repository](https://github.com/gsd-build/get-shit-done) | 2026-05 | Repository | D |
| openspec | Fission AI — [OpenSpec](https://github.com/Fission-AI/OpenSpec) | 2026-09 (1.13.2) | Repository | D |
| ralph | G. Huntley (pattern) — [snarktank/ralph](https://github.com/snarktank/ralph) | 2026-02 | Repository | D |
| rulesync | [rulesync](https://github.com/dyoshikawa/rulesync) ([npm](https://www.npmjs.com/package/rulesync)) | 2026-09-24 (v18.0.0) | Repository | D |
| speckit | GitHub — [Spec Kit](https://github.com/github/spec-kit) | 2026-09-24 (1.0.11) | Repository | C |
| superpowers | J. Vincent — [Superpowers](https://github.com/obra/superpowers) | 2026-09-18 (v6.4.1) | Repository | D |
| zhang-2026-ace | Zhang et al. — [Agentic Context Engineering (ACE)](https://arxiv.org/abs/2510.04618) ([OpenReview](https://openreview.net/forum?id=eC4ygDs02R)) | 2026 (ICLR) | Paper | A |

A8 also cites `roocode-shutdown`, a line proposed by the A3 verification. `speckit-issues` is no longer cited by A8: its issues remain unreadable in session.

## Still unverified

- **GitHub issues** (github.com inaccessible outside clones): Spec Kit #75 ("illusion of work"), #1174, #1191, #916; BMAD #1235; SuperClaude #299.
- **Dates taken from the GitHub API**: archiving of GSD's original repository (2026-06-26), creation of Grok Build (2026-07-14) and DeepSeek Harness (2026-08-13). Only the "GSD Has Moved" README (last commit 2026-05-31) is verified.
- **BMAD "42 platforms (v6.10)"**: not re-verified; 48 in v6.12.0.
- **Compound Packs**: introduction date absent from the changelogs; present in 3.28.2.
- **Graphiti**: date of the fix for retroactive imports unknown.
- **Mistral OCR 4**: European hosting of the API.
- **RouteLLM, Not Diamond, Plano**: "2024 gains not replicated" falls under A5.
- **Kilo Code**: license verified on the CLI (npm) only, not on the extension.
