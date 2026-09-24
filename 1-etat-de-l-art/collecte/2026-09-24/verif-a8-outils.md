# Vérification A8 — Socle et spécialisation, et catalogue d'outils (2026-09-24)

*Relecture, dans les sources primaires, des affirmations de [a8-socle-specialisation.md](../../a8-socle-specialisation.md) et d'[outils.md](../../outils.md) (collecte : [outils-ecosysteme](../2026-09-23/outils-ecosysteme.md)). Réseau ouvert : dépôts lus dans des clones faits le 2026-09-24 (github.com web, issues et API restent inaccessibles), registres npm et PyPI (versions, dates, licences, contenu des paquets), docs officielles, arXiv et OpenReview ; openai.com lu via r.jina.ai.*

**Bilan : 108 affirmations vérifiées — 72 confirmées, 11 corrigées, 20 nuancées, 0 infirmée, 5 non vérifiables**, plus 2 ajouts. Principales corrections : chiffres de Gloaguen (v2), BMAD sur 48 plateformes, chemins légers de Spec Kit, profils d'Agent OS, capitalisation entre projets, licence du Claude Agent SDK, Aider, Graphiti, rulesync.

## A8

| Clé ou outil | URL lue | Verdict | Détail |
|---|---|---|---|
| agent-os (C1, taxonomie) | [doc Profiles](https://buildermethods.com/agent-os/profiles) ; [dépôt](https://github.com/buildermethods/agent-os) : `config.yml`, `profiles/` | nuancé | Profils prévus « for different project types, clients, or contexts », mais un seul livré (`default`, un fichier `tech-stack.md`). Aucune taxonomie fournie. |
| bmad (C1, taxonomie) | [modules](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/fr/reference/modules.md) ; `skills/bmad-prd/customize.toml` | nuancé | Game Dev Studio : « plus de 21 types de jeux », dans un seul domaine. Le PRD s'adapte « to the product, project type, and domain », sans liste de types. |
| claudecode-memory (C1, instructions hiérarchiques) | [memory](https://code.claude.com/docs/en/memory) | confirmé | `CLAUDE.md` par répertoire, chargés au lancement ou à la demande ; `AGENTS.md` lu. |
| speckit (C1, constitution, presets de gouvernance) | [dépôt](https://github.com/github/spec-kit) : `presets/catalog.json`, `presets/catalog.community.json` | nuancé | `constitution.md` confirmé. Presets officiels : 2 (Lean Workflow, Constitution Template Sync). Les presets de gouvernance cités (Secure Development Assurance, OpenUP, Autonomous Run) sont parmi les 39 presets communautaires. |
| speckit (C1–C2, bundles par rôle) | `README.md`, `bundles/catalog*.json` | confirmé | « Extensions add capabilities, presets adapt existing behavior, workflows automate steps, and bundles package a role-based setup. Use project-local overrides… ». Bundles : 2 officiels (Guided Bug Fix, Idea Assessment Pipeline), 2 communautaires. Version 1.0.11 (2026-09-24). |
| bmad (C1–C2, modules) | [modules](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/fr/reference/modules.md) ; `CHANGELOG.md` | confirmé | Builder, Creative Intelligence Suite, Game Dev Studio, Test Architect ; bmad-loop (v6.10, 2026-07-03). |
| agent-os (C1–C2, profils de stack) | [doc Profiles](https://buildermethods.com/agent-os/profiles) ; `CHANGELOG.md` | nuancé | Un profil = fichiers de standards Markdown, avec héritage (« child profiles override specific standards ») et `sync-to-profile.sh` (projet → profil). Motifs : « By tech stack », « By client », « By context ». v3.0 du 2026-01-20. |
| bmad (C1–C2, personas) | `skills/bmad-agent-architect/customize.toml` | confirmé | « Winston… is the hardcoded identity of this agent. Customize the persona and menu below to shape behavior without changing who the agent is. » |
| claudecode-plugins (C1, skills) | [plugins](https://code.claude.com/docs/en/plugins) | confirmé | Skills, agents, hooks, MCP, LSP dans un plugin versionné. |
| archon (C1–C2) | [dépôt](https://github.com/coleam00/Archon) : `README.md` | confirmé | « Same-named workflow files in your repo override bundled defaults. » `.archon/workflows/<pack>/<workflow>/` ; 19 workflows par défaut ; MIT ; 0.10.1. |
| bmad (C1, cérémonie) | `CHANGELOG.md` | confirmé | Voir C5. |
| omo (C1, routage par rôle) | [dépôt](https://github.com/code-yeongyu/oh-my-openagent) : `README.md` | confirmé | Catégories `visual-engineering`, `deep`, `quick`, `ultrabrain`, chacune liée à un modèle. BMAD v6.11 : `implementation_handoff` envoie l'implémentation vers un autre modèle ou CLI. |
| beads, ralph, compound-engineering (C1, mémoire) | READMEs | confirmé | `bd ready` / `--claim` ; `progress.txt` ; `docs/solutions/`. |
| compound-engineering, superpowers (C1, multi-harness) | READMEs | confirmé | Compound Engineering : « runs on 14 agent hosts », 36 skills. |
| claudecode-plugins (C2, `claude plugin eval`) | [plugin-evals](https://code.claude.com/docs/en/plugin-evals) ; [plugins-reference](https://code.claude.com/docs/en/plugins-reference) ; [whats-new](https://code.claude.com/docs/en/whats-new) | confirmé | Semaine 37 (2026-09-07 au 11, v2.1.263–269) ; requiert v2.1.269. Par défaut, 3 essais par cas avec le plugin et 3 sans ; Δ = avec − sans. |
| compound-engineering (C2, packs) | [Compound Packs](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/guides/packs.md) | ajout | « Experimental ». Règles Markdown (`title`, `applies_when`) lues par la planification et la revue, citées à chaque usage ; locales ou dépôts git épinglés, partagées entre dépôts. « A pack is not a skill… a pack is something CE must know. » Présent en 3.28.2 (2026-09-22). |
| (C3, convergence) | BMAD `CHANGELOG.md` v6.11 ; [ccpm](https://github.com/automazeio/ccpm) | confirmé | BMAD `bmad-project-context` écrit un bloc vérifié dans `AGENTS.md` ; ccpm est une Agent Skill. |
| superpowers (C3, 15) | `README.md`, `RELEASE-NOTES.md` | confirmé | 15 harnesses (16 sections d'installation : Codex App et Codex CLI séparés). v6.4.1 du 2026-09-18. |
| bmad (C3, 42) | [npm bmad-method 6.12.0](https://registry.npmjs.org/bmad-method), `tools/installer/ide/platform-codes.yaml` | corrigé | 48 plateformes, aucune suspendue (dont Roo Code et Windsurf). |
| openspec (C3, 30+) | `README.md`, `docs/supported-tools.md` ; [npm](https://registry.npmjs.org/@fission-ai%2Fopenspec) | confirmé | « we support 30+ tools » ; 39 outils nommés plus une cible `.agents` partagée. 1.13.2 (2026-09-23), MIT. |
| (C4, quatre axes) | [doc Profiles](https://buildermethods.com/agent-os/profiles) | nuancé | Inférence maintenue ; Agent OS ajoute le client comme axe de profil. |
| speckit-issues #75 (C5, « illusion of work ») | — | non vérifiable | Issue GitHub inaccessible ; le titre n'apparaît que dans un résultat de moteur de recherche. Remplacé par Böckeler, vérifié. |
| speckit-issues #1174 (C5, pas de chemin léger) | `CHANGELOG.md`, `presets/lean/README.md` | corrigé | Périmé. Preset `lean` intégré depuis 0.6.1 (2026-04-10) : « without the ceremony of the full templates ». Extension communautaire TinySpec (2026-04-10). Bundle officiel de correction de bogue (1.0.9, 2026-09-21). |
| speckit-issues #1191, #916 (C5, évolution des specs) | [evolving-specs](https://github.com/github/spec-kit/blob/main/docs/guides/evolving-specs.md) | nuancé | Issues illisibles ; un guide « Evolving Specs in Existing Projects » (flow-forward, living spec) existe désormais. |
| boeckeler-2025-sdd (C5, Spec Kit) | [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | confirmé | 2025-10-15 ; outils essayés en 2025-09. « spec-kit created a LOT of markdown files… very verbose and tedious to review » ; « in the same time… I could have implemented the feature with “plain” AI-assisted coding ». |
| boeckeler-2025-sdd (C5, Kiro) | idem | confirmé | « turned this small bug into 4 “user stories” with a total of 16 acceptance criteria ». La clé pointait vers une discussion HN : URL à corriger. |
| openspec (C5) | `README.md` | confirmé | « built for brownfield not just greenfield », « lightweight spec layer ». Spec Kit « Thorough but heavyweight » : discours de l'éditeur. |
| bmad (C5, v6.12) | `CHANGELOG.md` | confirmé | v6.12.0 datée 2026-09-03 (npm : 2026-09-04 UTC). « Build decides how much ceremony a change needs after investigating it, not before. Simple changes now get a two-section spec… ». |
| bmad (C6, développeur) | [skills-and-agents](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/skills-and-agents.md) | confirmé | Amelia : `BD`, `QA`, `CR`, `SP`, `ER` (build, tests, revue de code, sprint, rétrospective). Rédactrice technique (Paige) retirée en v6.11. |
| superpowers (C6) | `skills/` | confirmé | 15 skills, aucun persona : TDD, revue demandée et reçue, `verification-before-completion`. |
| bmad (C6, valeur des points de contrôle) | `CHANGELOG.md` v6.11 (#2675) | nuancé | Inférence désormais appuyée par une mesure interne : sur Claude et Codex, le persona « cynical, jaded reviewer » « made no difference to residual-bug hit rate », contrairement à l'exigence d'au moins dix constats. Mesure de l'éditeur. |
| compound-engineering (C7) | `README.md` | confirmé | « Each unit of engineering work should make subsequent units easier ». `/ce-compound` écrit dans `docs/solutions/`, relu par `/ce-brainstorm` et `/ce-plan`. |
| ralph (C7) | `README.md`, `prompt.md` | confirmé | « After each iteration, Ralph updates the relevant AGENTS.md files with learnings » ; le prompt limite aux « genuinely reusable knowledge ». Dernier commit 2026-02-01. |
| zhang-2026-ace (C7) | [arXiv 2510.04618](https://arxiv.org/abs/2510.04618) ; [OpenReview](https://openreview.net/forum?id=eC4ygDs02R) | confirmé | ICLR 2026, poster. « structured, incremental updates » ; +10,6 % (agents), +8,6 % (finance). Curation par un LLM, guidée par le retour d'exécution. |
| gloaguen-2026-agentsmd (C7) | [arXiv 2602.11988](https://arxiv.org/abs/2602.11988) v1 et v2 (HTML) | corrigé | v2 (2026-06-23) : générés par LLM −0,5 point (SWE-bench) et −2 points (CTXbench), non significatifs (p = 0,87 ; 0,37), coût +20 % et +23 %. Écrits par les développeurs : +2,4 points (p = 0,21), meilleurs que les générés (p = 0,038), coût jusqu'à +19 %. « useful for specifying non-standard coding practices ». v1 : −3 % et +4 %. |
| agent-os, compound-engineering (C7, entre projets) | doc Profiles ; Compound Packs | nuancé | Les trois exemples du constat sont internes à un projet. Entre projets : `sync-to-profile.sh` (Agent OS v3) et Compound Packs (expérimental). |
| superpowers, bmad (C8, évaluation) | `README.md` (`superpowers-evals`) ; `RELEASE-NOTES.md` ; BMAD `CHANGELOG.md` | confirmé | Aucune évaluation indépendante trouvée. Mesures internes seulement : évaluations de skills de Superpowers, A/B de BMAD. |
| (C8, spécificités d'agence) | doc Profiles ; `presets/catalog.community.json` | nuancé | Agent OS suggère des profils par client (« client-acme ») ; presets communautaires Spec Kit « Fiction Book Writing », « Screenwriting », « Game Narrative Writing ». Rien sur la confidentialité. |
| gsd (C8) | [ancien dépôt](https://github.com/gsd-build/get-shit-done) ; [gsd-core](https://github.com/open-gsd/gsd-core) ; npm `get-shit-done-cc`, `@opengsd/gsd-core` | confirmé | README d'origine : « GSD Has Moved… continues as GSD Core » (dernier commit 2026-05-31). `get-shit-done-cc` déprécié (1.42.3, 2026-05-16) ; `@opengsd/gsd-core` créé le 2026-05-30, 1.14.0 le 2026-09-14 ; historique repris depuis 2025-12-15. MIT. |
| roocode-shutdown (C8 ; clé proposée par A3) | [dépôt](https://github.com/RooCodeInc/Roo-Code) : `README.md` | confirmé | « The Roo Code Extension was shut down on May 15th » (2026) ; renvoie vers Zoo Code et Cline. Apache-2.0. |
| bloop-2026-shutdown (C8) | [Goodbye bloop](https://www.vibekanban.com/blog/shutdown) ; [dépôt](https://github.com/BloopAI/vibe-kanban) | nuancé | 2026-04-10 : fermeture de l'éditeur ; « The Vibe Kanban project will live on, open source and community maintained » ; services distants retirés après 30 jours. npm 0.1.44 (2026-04-24) ; commits jusqu'au 2026-09-19. Apache-2.0. |

## Outils

| Clé ou outil | URL lue | Verdict | Détail |
|---|---|---|---|
| Claude Code (version) | [npm](https://registry.npmjs.org/@anthropic-ai%2Fclaude-code) | corrigé | `latest` 2.1.281 (2026-09-23) ; `next` 2.1.282 (2026-09-24) ; `stable` 2.1.273. 2.1.280 date du 2026-09-22. |
| Claude Code (licence, modèles) | npm (« SEE LICENSE IN README.md ») ; [llm-gateway](https://code.claude.com/docs/en/llm-gateway) | confirmé | Propriétaire. « doesn't support routing Claude Code to non-Claude models through any gateway ». |
| Codex CLI | [npm](https://registry.npmjs.org/@openai%2Fcodex) ; `LICENSE` | confirmé | 0.156.1 (2026-09-23), alpha 0.158.0 ; Apache-2.0. |
| Codex (AGENTS.md) | [LF, 2025-12-09](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) | confirmé | « Released by OpenAI in August 2025, AGENTS.md… ». |
| Codex (Responses API) | `codex-rs/core/config.schema.json` ; `codex-rs/model-provider-info/src/lib.rs` | confirmé | `WireApi` n'accepte que `responses`. Fournisseurs intégrés : OpenAI, Amazon Bedrock, Ollama, LM Studio, tous en Responses. |
| Codex (GPT-6) | [Codex models](https://developers.openai.com/codex/models) | confirmé | `gpt-6-sol` recommandé ; gpt-5.5 retiré de Codex le 2026-10-14. |
| OpenCode | [npm](https://registry.npmjs.org/opencode-ai) ; docs `providers.mdx`, `share.mdx`, `permissions.mdx` (dépôt) | confirmé | 1.18.32 (2026-09-21), MIT. « 75+ LLM providers and it supports running local models ». Liens de partage publics (« publicly accessible to anyone with the link »), manuels par défaut. Pas de sandbox : règles allow/ask/deny seulement. |
| Copilot CLI | [changelog GA](https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/) ; [npm](https://registry.npmjs.org/@github%2Fcopilot) | confirmé | GA le 2026-02-25 ; 1.0.88 (2026-09-22) ; licence propriétaire (redistribution non modifiée seulement). |
| Cline, Kilo Code | npm `cline`, `@kilocode/cli` | confirmé | 3.0.65 (2026-09-24), Apache-2.0 ; 7.7.9 (2026-09-23), MIT. |
| Goose | [dépôt](https://github.com/aaif-goose/goose) | confirmé | Apache-2.0 ; « goose is part of the Agentic AI Foundation (AAIF) ». |
| OpenHands | [dépôt](https://github.com/OpenHands/OpenHands) | confirmé | MIT ; « Run OpenHands, Claude Code, Codex, Gemini, or any ACP-compatible agent ». |
| Pi | [dépôt](https://github.com/earendil-works/pi) ; npm `@earendil-works/pi-coding-agent` | confirmé | MIT ; 0.87.1 (2026-09-22) ; « does not include a built-in permission system ». |
| Antigravity CLI, Grok Build, DeepSeek Harness | [agy](https://github.com/google-antigravity/antigravity-cli) ; [grok-build](https://github.com/xai-org/grok-build) ; [deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | confirmé | agy : dépôt sans source ni licence, 1.2.10 (2026-09-24). Grok Build : Apache-2.0, contributions externes refusées. DeepSeek Harness : MIT, « developer preview ». |
| Aider | [PyPI aider-chat](https://pypi.org/pypi/aider-chat/json) | corrigé | 0.86.0 (2025-08-09), 0.86.1 (2025-08-13), 0.86.2 (2026-02-12). Aucune version mineure depuis 2025-08. Apache-2.0. |
| Gemini CLI | [Google Developers Blog, 2026-05-19](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) ; [npm](https://registry.npmjs.org/@google%2Fgemini-cli) | confirmé | « On June 18, 2026, Gemini CLI… will stop serving requests for Google AI Pro and Ultra, as well as those using it free of charge ». Reste servi via Code Assist Standard ou Enterprise et clés API payantes ; 0.61.0 (2026-09-24). Le README npm annonce encore l'offre gratuite. |
| OmO (licence) | `LICENSE.md` | confirmé | « Sustainable Use License » 1.0 : « only for your own internal business purposes or for non-commercial or personal use ». |
| OmO (dérive GPT-5.6) | commit `13a034b83` ; `CHANGELOG.md` 5.0.0-beta.8 | confirmé | Commit du 2026-08-14 : « GPT-5.6 made the dual high-accuracy review non-convergent… (34 rounds observed in #6128) » ; 5.0.0-beta.8 (2026-08-17) plafonne la boucle de revue à 5 tours. Le README route désormais `ultrabrain` vers GPT-6 Astra. |
| BMAD (licence) | `LICENSE` ; npm | confirmé | MIT. |
| BMAD (80 000 à 100 000 tokens) | — | non vérifiable | Issue #1235 (2026-01), antérieure au passage de 14 à 8 skills cœur (v6.11). |
| Spec Kit (« lourd ») | voir C5 | nuancé | MIT ; verbeux selon Böckeler ; preset `lean` depuis 2026-04-10. |
| OpenSpec | `LICENSE` | confirmé | MIT ; aucune évaluation publiée. |
| Superpowers (« pas d'évaluation ») | `README.md` ; `RELEASE-NOTES.md` | corrigé | Évaluations internes du comportement des skills (`superpowers-evals`). MIT. |
| Compound Engineering | `LICENSE` ; `plugin.json` | confirmé | MIT ; 3.28.2. |
| Beads | [dépôt](https://github.com/gastownhall/beads) : `README.md` | nuancé | MIT ; dépendances, `bd ready`, `bd update --claim`. Dolt embarqué dans le processus par défaut ; serveur Dolt pour plusieurs écrivains. npm `@beads/bd` 1.3.0 (2026-09-15). |
| Gas Town | [dépôt](https://github.com/gastownhall/gastown) : `README.md` | confirmé | MIT. Go 1.26.2+, Beads 0.57.0+, sqlite3, ICU, tmux 3.0+ ; ou Docker. Dernier commit 2026-07-23. |
| Boucle Ralph | `README.md` | confirmé | MIT ; contexte vierge ; « Ralph only works if there are feedback loops ». |
| Task Master, ccpm | npm `task-master-ai` ; [ccpm](https://github.com/automazeio/ccpm) | confirmé | « MIT WITH Commons-Clause », 0.43.1 (2026-03-31), rien depuis. ccpm : MIT, Agent Skill, dernier commit 2026-03-18. |
| SuperClaude | `README.md` ; PyPI | confirmé | MIT ; 4.3.0 (2026-03-22) ; Claude Code uniquement ; plugins v5 : « No ETA ». |
| SuperClaude (32 % du contexte) | — | non vérifiable | Issue #299 (2025-08). |
| Agent teams | [agent-teams](https://code.claude.com/docs/en/agent-teams) | confirmé | « experimental and disabled by default » ; « Token costs scale linearly ». |
| container-use | [dépôt](https://github.com/dagger/container-use) | confirmé | Apache-2.0 ; « stability-experimental » ; un conteneur et une branche par agent, serveur MCP. Dernier commit 2026-08-12. |
| Omnigent, qm | [omnigent](https://github.com/omnigent-ai/omnigent) ; [qm](https://github.com/yc-software/qm) | confirmé | Omnigent : Apache-2.0, « alpha », premier commit 2026-06-13. qm : MIT, premier commit 2026-07-29 (« Fresh repo history »). |
| Vibe Kanban | voir C8 | nuancé | Éditeur fermé ; maintenance communautaire. |
| Pydantic AI | [PyPI pydantic-ai-slim 2.49.0](https://pypi.org/pypi/pydantic-ai-slim/json) (wheel) | confirmé | MIT ; `TypeSafeProvider` « serves the Jev models », extra `typesafe`. |
| Claude Agent SDK | [PyPI claude-agent-sdk](https://pypi.org/pypi/claude-agent-sdk/json) ; npm `@anthropic-ai/claude-agent-sdk` (`LICENSE.md`) | corrigé | Python : classifieur MIT, mais « Use of this SDK is governed by Anthropic's Commercial Terms of Service ». TypeScript : « © Anthropic PBC. All rights reserved ». |
| OpenAI Agents SDK | [models](https://openai.github.io/openai-agents-python/models/) | confirmé | « Any-LLM and LiteLLM as best-effort, beta adapter integrations ». 0.22.3, MIT. |
| LangGraph, Deep Agents | PyPI | confirmé | MIT ; langgraph 1.2.12, deepagents 0.7.18. |
| DSPy, GEPA | PyPI | confirmé | MIT ; DSPy 3.3.1 (3.4.0b1 le 2026-09-11) ; GEPA 0.1.4. |
| LiteLLM | PyPI (licence du wheel) | nuancé | MIT, sauf le dossier `enterprise/`. |
| Graphiti (licence, principe) | `LICENSE` ; `graphiti_core/utils/maintenance/edge_operations.py` | confirmé | Apache-2.0 ; invalidation par `invalid_at` et `expired_at`. |
| Graphiti (import ancien) | `mcp_server/src/graphiti_mcp_server.py` | corrigé | Périmé : `add_memory` accepte `reference_time` ; `delete_episode` appelle `remove_episode`, qui « cascades cleanup… unlike EpisodicNode.delete which would orphan them ». graphiti-core 0.30.2. |
| Basic Memory | `LICENSE` ; `README.md` | confirmé | AGPL-3.0 ; Markdown local, MCP ; offre cloud payante en plus. |
| Letta Code | npm `@letta-ai/letta-code` | confirmé | Apache-2.0 ; MemFS : « All context… is tracked via git ». |
| mem0, Cognee | PyPI | confirmé | Apache-2.0. |
| claude-mem | npm `claude-mem` 13.25.3 | corrigé | Licence Apache-2.0 (absente du catalogue). L'installateur propose de se connecter au « claude-mem observer » hébergé (30 jours d'essai) ; désactivable (`--provider`, `CLAUDE_MEM_ONLINE_OPTIN=false`). |
| Docling | PyPI `docling-slim` 2.130.0, `docling-core` 2.98.0 | confirmé | MIT ; `InputFormat.EMAIL: ["eml", "msg"]` ; `ProvenanceItem` : `page_no`, `bbox`, `charspan`. |
| MarkItDown | [dépôt](https://github.com/microsoft/markitdown) | confirmé | MIT ; « may not be the best option for high-fidelity document conversions ». |
| MinerU | [LICENSE.md](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md) | nuancé | Apache-2.0 plus conditions : licence commerciale au-delà de 100 M d'utilisateurs actifs mensuels ou 20 M$ de revenu mensuel ; mention obligatoire pour tout service en ligne offert à des tiers. |
| Mistral OCR 4 | [annonce, 2026-06-23](https://mistral.ai/news/ocr-4/) | confirmé | « single container for fully self-hosted deployments » ; confiance « per-page and per-word » ; 4 $ par 1 000 pages. |
| Mistral OCR 4 (« API européenne ») | — | non vérifiable | Localisation de l'API non vérifiée. |
| Granola, Notion, Google Meet | [Granola MCP](https://docs.granola.ai/help-center/sharing/integrations/mcp) ; [Notion MCP](https://developers.notion.com/docs/mcp-supported-tools) ; [Workspace MCP](https://developers.google.com/workspace/guides/configure-mcp-servers) | nuancé | Granola : MCP officiel. Notion : `notion-query-meeting-notes` (plan Business et Notion AI). Google : pas de serveur MCP Meet ; les serveurs Workspace (Docs, Drive…) sont en « Developer Preview ». |
| Jev | [models](https://docs.typesafe.ai/models.md) ; [privacy policy](https://typesafe.ai/legal/privacy-policy) ; [DPA](https://typesafe.ai/legal/data-processing) | confirmé | jev-1.13.0 : 0,042 $ par million de tokens d'entrée, sortie gratuite ; texte seul, 64K tokens par requête. « The Services are hosted in the United States » ; clauses contractuelles types UE ; ZDR pour les entreprises. |
| Laya, kev, SemIf | READMEs des dépôts | nuancé | Laya : `POST /v1/systemone`, « same… wire protocol as TypeSafe's hosted Jev API », Apache-2.0. kev : « The API matches TypeSafe's System One », Apache-2.0. SemIf : même principe, sans cette API, MIT. |
| Nimble, poorjev (repris d'A5) | [nimble](https://github.com/bespokelabsai/nimble) : `deploy/smoke.py` ; [PyPI poorjev](https://pypi.org/pypi/poorjev/json) | ajout | Nimble : serveur `POST /v1/systemone`, aucun fichier de licence dans le dépôt. poorjev : 0.1.0 (2026-09-20), MIT. Catalogue réorganisé selon l'API. |
| SetFit, GLiClass | PyPI | confirmé | Apache-2.0. |
| XGrammar, Outlines, Instructor, BAML | PyPI | confirmé | Apache-2.0, Apache-2.0, MIT, Apache-2.0. |
| RouteLLM, Not Diamond, Plano | PyPI ; `git ls-remote` | confirmé | RouteLLM 0.2.0 (2024-07-08), rien depuis ; notdiamond 1.7.0, Apache-2.0 ; katanemo/plano existe. |
| RouteLLM… (« gains non répliqués ») | — | non vérifiable | Relève d'A5, non revérifié ici. |
| Migrations natives | [commands](https://code.claude.com/docs/en/commands) ; `codex-rs/tui/src/slash_command.rs` | confirmé | Claude Code `/import [codex\|gemini\|cursor]` (v2.1.213+) : instructions, MCP, commandes, sous-agents, skills ; « Not available on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry… ». Codex `/import` depuis Claude Code. |
| rulesync | [npm](https://registry.npmjs.org/rulesync) (champ `time`) ; `README.md` | corrigé | 18.0.0 le 2026-09-24 ; 1.0.0 le 2025-09-16 ; 8 versions majeures entre v9 (2026-06-25) et v16 (2026-07-29). 50 cibles au tableau, colonnes hooks et permissions. MIT. |
| ruler | npm `@intellectronica/ruler` | confirmé | MIT ; 0.3.44 (2026-06-30). |
| OTel de Claude Code | [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) | nuancé | `skill.name`, `agent.name`, `plugin.name` sur le compteur de coût ; mais agents définis par l'utilisateur → « custom » et skills de plugins tiers → « third-party ». Étiquettes libres via `OTEL_RESOURCE_ATTRIBUTES`. |
| ccusage | `README.md` | corrigé | 18 sources exactement (pas « plus de 18 ») ; prix LiteLLM ; MIT ; 20.0.24 (2026-09-21). |
| Harbor | `LICENSE` ; `README.md` | confirmé | Apache-2.0 (le catalogue disait « open source ») ; « Evaluate arbitrary agents like Claude Code, OpenHands, Codex CLI ». |
| Inspect | [inspect.aisi.org.uk](https://inspect.aisi.org.uk/) ; [catalogue](https://ukgovernmentbeis.github.io/inspect_evals/) | nuancé | « over 200 pre-built evaluations » ; le catalogue en liste 171 (129 internes, 42 externes). MIT. |
| Langfuse | [annonce Langfuse](https://langfuse.com/blog/joining-clickhouse) ; [ClickHouse](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability) ; `LICENSE` | nuancé | Rachat annoncé le 2026-01-16 ; « no planned changes to licensing ». MIT hors dossiers `ee/`. |
| OpenLIT, Phoenix | PyPI | confirmé | Apache-2.0 ; Elastic-2.0. |
| promptfoo | [openai.com](https://openai.com/index/openai-to-acquire-promptfoo/) (via r.jina.ai) ; `README.md` | confirmé | Annonce du 2026-03-09 ; README : « Promptfoo is now part of OpenAI… remains open source and MIT licensed ». |
| Warp, Claude Squad, Crush | fichiers de licence des dépôts | confirmé | Warp : `LICENSE-AGPL` et `LICENSE-MIT` ; Claude Squad : AGPL-3.0 ; Crush : FSL-1.1-MIT. |

## Nouvelles sources

Lignes proposées pour [sources.md](../../sources.md) (remplacements et ajouts).

| Clé | Référence | Date | Type | Niveau |
|---|---|---|---|---|
| agent-os | Builder Methods — [Agent OS](https://github.com/buildermethods/agent-os) ; [doc : Profiles](https://buildermethods.com/agent-os/profiles) | 2026-01 (v3.0) | Dépôt, doc | D |
| archon | coleam00 — [Archon](https://github.com/coleam00/Archon) | 2026-09 (0.10.1) | Dépôt | D |
| bloop-2026-shutdown | L. Knight-Webb (bloop) — [Goodbye bloop](https://www.vibekanban.com/blog/shutdown) (Vibe Kanban) | 2026-04-10 | Blog éditeur | C |
| bmad | [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) ([changelog](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)) | 2026-09-03 (v6.12.0) | Dépôt | D |
| boeckeler-2025-sdd | B. Böckeler (Thoughtworks) — [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | 2025-10-15 | Blog praticien | D |
| claudecode-plugins | Anthropic — [Claude Code : plugins](https://code.claude.com/docs/en/plugins) ; [plugin evals](https://code.claude.com/docs/en/plugin-evals) | 2026-09 | Doc | C |
| compound-engineering | Every — [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) ; [Compound Packs](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/guides/packs.md) (expérimental) | 2026-09 (3.28.2) | Dépôt | D |
| gloaguen-2026-agentsmd | Gloaguen et al. (ETH Zürich) — [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | 2026-02 (v2 : 2026-06-23) | Préprint | B |
| gsd | Open GSD — [GSD Core](https://github.com/open-gsd/gsd-core) ; [ancien dépôt](https://github.com/gsd-build/get-shit-done) | 2026-05 | Dépôt | D |
| openspec | Fission AI — [OpenSpec](https://github.com/Fission-AI/OpenSpec) | 2026-09 (1.13.2) | Dépôt | D |
| ralph | G. Huntley (motif) — [snarktank/ralph](https://github.com/snarktank/ralph) | 2026-02 | Dépôt | D |
| rulesync | [rulesync](https://github.com/dyoshikawa/rulesync) ([npm](https://www.npmjs.com/package/rulesync)) | 2026-09-24 (v18.0.0) | Dépôt | D |
| speckit | GitHub — [Spec Kit](https://github.com/github/spec-kit) | 2026-09-24 (1.0.11) | Dépôt | C |
| superpowers | J. Vincent — [Superpowers](https://github.com/obra/superpowers) | 2026-09-18 (v6.4.1) | Dépôt | D |
| zhang-2026-ace | Zhang et al. — [Agentic Context Engineering (ACE)](https://arxiv.org/abs/2510.04618) ([OpenReview](https://openreview.net/forum?id=eC4ygDs02R)) | 2026 (ICLR) | Article | A |

A8 cite aussi `roocode-shutdown`, ligne proposée par la vérification A3. `speckit-issues` n'est plus cité par A8 : ses issues restent illisibles en session.

## Toujours non vérifié

- **Issues GitHub** (github.com inaccessible hors clones) : Spec Kit #75 (« illusion of work »), #1174, #1191, #916 ; BMAD #1235 ; SuperClaude #299.
- **Dates tirées de l'API GitHub** : archivage du dépôt d'origine de GSD (2026-06-26), création de Grok Build (2026-07-14) et de DeepSeek Harness (2026-08-13). Seul le README « GSD Has Moved » (dernier commit 2026-05-31) est vérifié.
- **BMAD « 42 plateformes (v6.10) »** : non revérifié ; 48 en v6.12.0.
- **Compound Packs** : date d'introduction absente des changelogs ; présents en 3.28.2.
- **Graphiti** : date de la correction des imports rétroactifs inconnue.
- **Mistral OCR 4** : hébergement européen de l'API.
- **RouteLLM, Not Diamond, Plano** : « gains de 2024 non répliqués » relève d'A5.
- **Kilo Code** : licence vérifiée sur le CLI (npm) seulement, pas sur l'extension.
