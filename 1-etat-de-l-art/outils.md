# Outils

Sélection utile au projet, au 2026-09-23. Le catalogue complet, avec ses sources, est dans la [collecte](collecte/2026-09-23/outils-ecosysteme.md).

**Pertinence :** ★★★ à tester dans le POC · ★★ option · ★ à surveiller · ✗ à éviter.

## Agents de code

| Outil | Licence | Statut 2026-09 | Pertinence | Note |
|---|---|---|---|---|
| Claude Code | Propriétaire | Très actif (v2.1.280) | ★★★ | Écosystème le plus riche : skills, plugins, OTel. Modèles Claude uniquement |
| Codex CLI | Apache-2.0 | Très actif (0.156) | ★★★ | Origine d'`AGENTS.md`. Responses API uniquement. GPT-6 disponible |
| OpenCode | MIT | Très actif | ★★★ | Plus de 75 fournisseurs, dont des modèles locaux. Pas de sandbox OS, partage de session public possible |
| Copilot CLI | Propriétaire | Disponible depuis 2026-02 | ★★ | Pour les clients sur GitHub |
| Cline, Kilo Code | Apache-2.0 / MIT | Actifs | ★★ | Dans l'IDE, multi-modèles |
| Goose | Apache-2.0 | Actif, gouverné par l'AAIF | ★★ | Gouvernance neutre |
| OpenHands | MIT | Actif | ★★ | Plateforme auto-hébergeable ; pilote d'autres agents via ACP |
| Pi | MIT | Actif | ★★ | Base minimale pour un harness maison |
| Antigravity CLI, Grok Build, DeepSeek Harness | Divers | Nouveaux (2026) | ★ | Harnesses d'éditeurs de modèles |
| Roo Code | — | Fermé (2026-05) | ✗ | À migrer |
| Aider | Apache-2.0 | Aucune version depuis 2025-08 | ✗ | Stagnant |
| Gemini CLI (comptes grand public) | Apache-2.0 | Plus servi depuis 2026-06 | ✗ | Remplacé par Antigravity CLI, propriétaire |

## Méthodes et surcouches

| Outil | Principe | Licence | Pertinence | Limite connue |
|---|---|---|---|---|
| OmO (oh-my-openagent) | Orchestration multi-modèles, routage par catégorie | SUL-1.0 (non OSI) | ★★★ comme cas d'étude | Dérive avec GPT-5.6 ([A6](a6-perennite.md)) |
| BMAD-METHOD | Rôles agiles, modules, cérémonie adaptative | MIT | ★★ | 80 000 à 100 000 tokens par étape signalés |
| Spec Kit | Specs d'abord, presets et bundles | MIT | ★★ | Lourd pour les petites tâches |
| OpenSpec | Specs légères, partir de l'existant | MIT | ★★ | Pas d'évaluation |
| Superpowers | Discipline par skills (TDD, revue) | MIT | ★★ | Pas d'évaluation |
| Compound Engineering | Capitaliser à chaque cycle | MIT | ★★ | — |
| Beads | Graphe de tâches avec dépendances et réservations | MIT | ★★ | Dépend de Dolt |
| Gas Town | Espace de travail multi-agents | MIT | ★ | Prérequis lourds |
| Boucle Ralph | Itérations à contexte vierge, état dans git | MIT | ★★ | Exige des tests pour ne pas cumuler les erreurs |
| Task Master, ccpm | PRD vers tâches ; issues GitHub et worktrees | MIT + Commons Clause / MIT | ★ | Licence restrictive (Task Master) |
| SuperClaude | Instructions comportementales pour Claude Code | MIT | ✗ | Claude Code uniquement ; 32 % du contexte consommé d'emblée |

## Orchestration parallèle

| Outil | Pertinence | Note |
|---|---|---|
| Sous-agents et worktrees natifs | ★★★ | Primitives stables de chaque outil |
| Agent teams (Claude Code) | ★ | Expérimental ; coût linéaire en nombre d'agents |
| container-use (Dagger) | ★★ | Un conteneur et une branche par agent, via MCP |
| Omnigent, qm | ★ | Couches au-dessus de plusieurs harnesses, apparues en juin et juillet 2026 |
| Vibe Kanban | ✗ | En arrêt progressif |

## Frameworks (API directe)

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Pydantic AI | MIT | ★★★ | Multi-fournisseurs, évaluations, OTel ; prend en charge Jev |
| Claude Agent SDK | MIT (usage soumis aux conditions d'Anthropic) | ★★ | Moteur de Claude Code en bibliothèque |
| OpenAI Agents SDK | MIT | ★★ | Adaptateurs non-OpenAI encore en bêta |
| LangGraph / Deep Agents | MIT | ★★ | Graphes durables, validation humaine |
| DSPy + GEPA | MIT | ★★ | Optimisation d'un prompt ou d'un skill pour chaque modèle |
| LiteLLM | MIT | ★★ | Passerelle (clés, budgets, journaux) |

## Connaissance et mémoire

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Graphiti (Zep) | Apache-2.0 | ★★ | Graphe temporel, invalidation sans suppression ; fragile sur l'import de données anciennes |
| Basic Memory | AGPL-3.0 | ★ | Markdown local, serveur MCP |
| Letta (letta-code) | Apache-2.0 | ★ | Mémoire en fichiers versionnés |
| mem0, Cognee | Apache-2.0 | ★ | Scores de benchmarks contestés |
| claude-mem | — | ✗ | Pousse désormais un service hébergé, problématique pour les données client |

## Ingestion de documents et réunions

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Docling | MIT | ★★★ | Local ; lit PDF, Office, emails (EML, MSG) ; ancres de page et de bloc |
| MarkItDown | MIT | ★★ | Léger, basse fidélité |
| MinerU | Apache-2.0 + conditions | ★★ | Très bon sur PDF ; relire la licence |
| Mistral OCR 4 | Propriétaire | ★★ | API européenne ou auto-hébergée ; confiance par mot |
| Granola, Notion, Google Meet | Propriétaires | ★★ | Notes de réunion interrogeables via MCP ; à traiter comme source de faible autorité |

## Décision, routage, sorties structurées

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| Jev (TypeSafe AI) | Service fermé | ★★★ | Classifieur zero-shot, 0,042 $ par million de tokens ; hébergé aux États-Unis uniquement ([A5](a5-adaptation-modeles.md)) |
| Laya, kev, SemIf | Ouverts | ★★★ | Même API que Jev, exécution locale |
| SetFit, GLiClass | Ouverts | ★★ | Classifieurs légers |
| XGrammar, Outlines, Instructor, BAML | Ouverts | ★★ | Garantissent la forme de la sortie, pas sa calibration |
| RouteLLM, Not Diamond, Plano | Divers | ★ | Gains de 2024 non répliqués |

## Synchronisation entre outils

| Outil | Pertinence | Note |
|---|---|---|
| Migrations natives (`/import` de Claude Code, migration de Codex) | ★★★ | Suffisent pour les instructions |
| rulesync | ★★ | Environ 50 cibles, dont hooks et permissions ; épingler la version (17 versions majeures en 15 mois) |
| ruler | ★ | Plus simple |

## Observabilité et évaluation

| Outil | Licence | Pertinence | Note |
|---|---|---|---|
| OTel de Claude Code | — | ★★★ | Coûts attribués par skill et par agent |
| ccusage | MIT | ★★★ | Plus de 18 CLI, à partir des journaux locaux ; coûts estimés |
| Harbor | Open source | ★★★ | Évalue des agents CLI en sandboxes |
| Inspect (UK AISI) | MIT | ★★ | Plus de 200 évaluations prêtes à l'emploi |
| Langfuse | MIT | ★★ | Auto-hébergeable ; propriété de ClickHouse depuis 2026-01 |
| OpenLIT, Phoenix | Apache-2.0 / ELv2 | ★★ | Backends OTel |
| promptfoo | MIT | ★ | Propriété d'OpenAI |

## Licences à surveiller

Ces licences posent problème surtout si l'agence redistribue ou héberge l'outil pour un client [JUR] :

- AGPL : Warp, Claude Squad, Basic Memory ;
- FSL : Crush ;
- SUL-1.0 : OmO ;
- Commons Clause : Task Master ;
- ELv2 : Phoenix.
