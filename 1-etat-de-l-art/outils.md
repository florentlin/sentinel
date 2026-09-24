# Outils

Sélection utile au projet, au 2026-09-24. Le catalogue complet, avec ses sources, est dans la [collecte](collecte/2026-09-23/outils-ecosysteme.md) ; les vérifications du 2026-09-24 sont dans la [note de vérification](collecte/2026-09-24/verif-a8-outils.md).

**Pertinence :** ★★★ à tester dans le POC · ★★ option · ★ à surveiller · ✗ à éviter.

## Agents de code

| Outil | Licence | Statut 2026-09 | Pertinence | Note |
|---|---|---|---|---|
| Claude Code | Propriétaire | Très actif (v2.1.281, 2026-09-23) | ★★★ | Écosystème le plus riche : skills, plugins, OTel. Modèles Claude uniquement |
| Codex CLI | Apache-2.0 | Très actif (0.156.1) | ★★★ | Origine d'`AGENTS.md`. Protocole Responses uniquement (OpenAI, Bedrock, Ollama, LM Studio). GPT-6 disponible |
| OpenCode | MIT | Très actif (1.18.32) | ★★★ | Plus de 75 fournisseurs, dont des modèles locaux. Pas de sandbox OS, partage de session public possible |
| Copilot CLI | Propriétaire | Disponible depuis le 2026-02-25 | ★★ | Pour les clients sur GitHub |
| Cline, Kilo Code | Apache-2.0 / MIT | Actifs | ★★ | Dans l'IDE, multi-modèles |
| Goose | Apache-2.0 | Actif, gouverné par l'AAIF | ★★ | Gouvernance neutre |
| OpenHands | MIT | Actif | ★★ | Plateforme auto-hébergeable ; pilote d'autres agents via ACP |
| Pi | MIT | Actif | ★★ | Base minimale pour un harness maison |
| Antigravity CLI, Grok Build, DeepSeek Harness | Propriétaire / Apache-2.0 / MIT | Nouveaux (2026) ; DeepSeek Harness en préversion | ★ | Harnesses d'éditeurs de modèles |
| Roo Code | Apache-2.0 | Fermé (2026-05-15) | ✗ | À migrer (fork communautaire : Zoo Code) |
| Aider | Apache-2.0 | Un correctif (2026-02) ; aucune version mineure depuis 2025-08 | ✗ | Stagnant |
| Gemini CLI (comptes grand public) | Apache-2.0 | Plus servi depuis le 2026-06-18 | ✗ | Remplacé par Antigravity CLI, propriétaire ; reste servi aux licences entreprise et aux clés API payantes |

## Méthodes et surcouches

| Outil | Principe | Licence | Pertinence | Limite connue |
|---|---|---|---|---|
| OmO (oh-my-openagent) | Orchestration multi-modèles, routage par catégorie | SUL-1.0 (non OSI) | ★★★ comme cas d'étude | Dérive avec GPT-5.6 ([A6](a6-perennite.md)) |
| BMAD-METHOD | Rôles agiles, modules, cérémonie adaptative | MIT | ★★ | 80 000 à 100 000 tokens par étape signalés (2026-01, avant l'allègement de v6.11) |
| Spec Kit | Specs d'abord, presets et bundles | MIT | ★★ | Verbeux ; preset `lean` pour les petites tâches depuis 2026-04 |
| OpenSpec | Specs légères, partir de l'existant | MIT | ★★ | Pas d'évaluation |
| Superpowers | Discipline par skills (TDD, revue) | MIT | ★★ | Évaluations internes seulement |
| Compound Engineering | Capitaliser à chaque cycle ; packs de règles partagés entre dépôts (expérimental) | MIT | ★★ | — |
| Beads | Graphe de tâches avec dépendances et réservations | MIT | ★★ | Adossé à Dolt (embarqué par défaut) |
| Gas Town | Espace de travail multi-agents | MIT | ★ | Prérequis lourds (Go, Beads, tmux), sauf via Docker |
| Boucle Ralph | Itérations à contexte vierge, état dans git | MIT | ★★ | Exige des tests pour ne pas cumuler les erreurs |
| Task Master, ccpm | PRD vers tâches ; issues GitHub et worktrees | MIT + Commons Clause / MIT | ★ | Licence restrictive (Task Master, sans version depuis 2026-03) |
| SuperClaude | Instructions comportementales pour Claude Code | MIT | ✗ | Claude Code uniquement ; en v4.0, 32 % du contexte consommé d'emblée, surtout par ses outils MCP (signalé en 2025-08) ; la v4.3 ne charge plus ses fichiers de règles |

## Orchestration parallèle

| Outil | Pertinence | Note |
|---|---|---|
| Sous-agents et worktrees natifs | ★★★ | Primitives stables de chaque outil |
| Agent teams (Claude Code) | ★ | Expérimental ; coût linéaire en nombre d'agents |
| container-use (Dagger) | ★★ | Un conteneur et une branche par agent, via MCP ; expérimental |
| Omnigent, qm | ★ | Couches au-dessus de plusieurs harnesses, apparues en juin et juillet 2026 |
| Vibe Kanban | ✗ | Éditeur fermé (2026-04-10) ; maintenance communautaire |

## Frameworks (API directe)

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Pydantic AI | MIT | ★★★ | Multi-fournisseurs, évaluations, OTel ; prend en charge Jev |
| Claude Agent SDK | Python : MIT ; TypeScript : propriétaire. Usage régi par les conditions commerciales d'Anthropic | ★★ | Moteur de Claude Code en bibliothèque |
| OpenAI Agents SDK | MIT | ★★ | Adaptateurs non-OpenAI (Any-LLM, LiteLLM) encore en bêta |
| LangGraph / Deep Agents | MIT | ★★ | Graphes durables, validation humaine |
| DSPy + GEPA | MIT | ★★ | Optimisation d'un prompt ou d'un skill pour chaque modèle |
| LiteLLM | MIT (hors `enterprise/`) | ★★ | Passerelle (clés, budgets, journaux) |

## Connaissance et mémoire

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Graphiti (Zep) | Apache-2.0 | ★★ | Graphe temporel, invalidation sans suppression ; import rétroactif daté (défauts signalés en 2026-05 corrigés) |
| Basic Memory | AGPL-3.0 | ★ | Markdown local, serveur MCP |
| Letta (letta-code) | Apache-2.0 | ★ | Mémoire en fichiers versionnés |
| mem0, Cognee | Apache-2.0 | ★ | Scores de benchmarks contestés |
| claude-mem | Apache-2.0 | ✗ | L'installation propose un service hébergé (désactivable), problématique pour les données client |

## Ingestion de documents et réunions

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Docling | MIT | ★★★ | Local ; lit PDF, Office, emails (EML, MSG) ; ancres de page et de bloc |
| MarkItDown | MIT | ★★ | Léger, basse fidélité |
| MinerU | Apache-2.0 + conditions | ★★ | Très bon sur PDF ; mention obligatoire pour un service en ligne, licence commerciale au-delà d'un seuil de taille |
| Mistral OCR 4 | Propriétaire | ★★ | API ou auto-hébergement (un conteneur) ; confiance par mot |
| Granola, Notion, Google Meet | Propriétaires | ★★ | Notes de réunion interrogeables via MCP (Meet : par les serveurs MCP Workspace, en préversion) ; à traiter comme source de faible autorité |

## Décision, routage, sorties structurées

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Jev (TypeSafe AI) | Service fermé | ★★★ | Classifieur zero-shot sur texte seul, 0,042 $ par million de tokens d'entrée ; hébergé aux États-Unis uniquement ([A5](a5-adaptation-modeles.md)) |
| Laya, kev, Nimble | Apache-2.0 (code de Nimble sans licence déclarée) | ★★★ | Même API que Jev (`POST /v1/systemone`), exécution locale |
| SemIf, poorjev | MIT | ★★ | Même motif (questions typées, probabilités), interface propre |
| SetFit, GLiClass | Ouverts | ★★ | Classifieurs légers |
| XGrammar, Outlines, Instructor, BAML | Ouverts | ★★ | Garantissent la forme de la sortie, pas sa calibration |
| RouteLLM, Not Diamond, Plano | Divers | ★ | Gains de 2024 non répliqués |

## Synchronisation entre outils

| Outil | Pertinence | Note |
|---|---|---|
| Imports natifs (`/import` de Claude Code et de Codex) | ★★★ | Suffisent pour les instructions ; copies ponctuelles, MCP et skills compris ; celui de Claude Code est indisponible chez les fournisseurs tiers |
| rulesync | ★★ | Environ 50 cibles, dont hooks et permissions ; épingler la version (18 versions majeures en un an ; v18.0.0 le 2026-09-24) |
| ruler | ★ | Plus simple |

## Observabilité et évaluation

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| OTel de Claude Code | — | ★★★ | Coûts attribués par skill et par agent ; noms d'agents personnalisés et de plugins tiers masqués |
| ccusage | MIT | ★★★ | 18 CLI, à partir des journaux locaux ; coûts estimés |
| Harbor | Apache-2.0 | ★★★ | Évalue des agents CLI en sandboxes |
| Inspect (UK AISI) | MIT | ★★ | Plus de 200 évaluations annoncées, 171 au catalogue |
| Langfuse | MIT (hors `ee/`) | ★★ | Auto-hébergeable ; propriété de ClickHouse depuis 2026-01 |
| OpenLIT, Phoenix | Apache-2.0 / ELv2 | ★★ | Backends OTel |
| promptfoo | MIT | ★ | Propriété d'OpenAI |

## Licences à surveiller

Ces licences posent problème surtout si l'agence redistribue ou héberge l'outil pour un client [JUR] :

- AGPL : Warp, Claude Squad, Basic Memory ;
- FSL : Crush ;
- SUL-1.0 : OmO ;
- Commons Clause : Task Master ;
- ELv2 : Phoenix ;
- Apache-2.0 avec conditions : MinerU.
