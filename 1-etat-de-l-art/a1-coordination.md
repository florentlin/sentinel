# A1 — Coordination multi-rôles

> **QR1** — Comment des rôles (agents et humains) parallèles ou dépendants restent-ils informés du travail des autres sans dégrader leur propre contexte ?
>
> Revue : 2026-09-23 · Collecte : [a1](collecte/2026-09-23/a1-coordination-multi-roles.md)

## Constats

1. **Le multi-agent paie en lecture parallélisable et coûte en écriture couplée.** Il consomme 3 à 15 fois plus de tokens. Il gagne +81 % sur les tâches parallélisables mais perd 39 à 70 % sur les tâches séquentielles. Deux agents pairs qui codent dans le même dépôt réussissent 30 % moins bien qu'un agent seul. [anthropic-2025-multiagent, anthropic-2026-multiagent, kim-2025-scaling, khatua-2026-cooperbench — B/C]
2. **Architecture qui tient en production :** hiérarchie peu profonde, contextes isolés, un seul écrivain par zone et une vérification séparée. On la retrouve chez Cursor (planners, workers, judge), chez Cognition en 2026 (« writes stay single-threaded ») et dans la délégation à un niveau de Codex et Claude Managed Agents. [cursor-2026-scaling, cognition-2026-multiagents, codex-subagents, claude-managed-agents — C]
3. **Découper par contexte, pas par rôle.** Des agents planner, implementer, tester et reviewer dépensent plus de tokens à se coordonner qu'à travailler. Imposer la séparation des rôles ne change pas le taux de réussite, et un vérificateur LLM approuve 49 % des soumissions en échec. MetaGPT concluait l'inverse avec les modèles de 2023. [anthropic-2026-multiagent, teambench-2026, hong-2024-metagpt — A/B/C]
4. **Isoler les contextes, partager des artefacts.** Un sous-agent rend un résumé de 1 000 à 2 000 tokens et des références (chemins, IDs). L'état durable vit hors contexte : graphe de tâches avec dépendances et réservations (claims), fichier de progression, liste de features en JSON, git. Communiquer davantage réduit les conflits de merge sans améliorer le succès. [anthropic-2025-context, anthropic-2025-harness, claudecode-agentteams, beads, khatua-2026-cooperbench — B/C]
5. **Les échecs dominants sont sémantiques.** Dans CooperBench, 42 % viennent d'attentes erronées sur l'autre, 32 % d'engagements non tenus et 26 % de la communication. Dans MAST, 37 % des échecs relèvent du désalignement inter-agents. Worktrees et merge queues règlent les conflits de fichiers, pas les décisions implicites. [khatua-2026-cooperbench, cemri-2025-mast, cognition-2025-dont — A/B/C]
6. **Un humain sollicité rarement, au bon moment, rapporte beaucoup.** Le taux de réussite monte de 30 % à 52 % avec un utilisateur simulé consulté dans seulement 10 % des tâches. Les primitives natives n'imposent aucun point de contrôle : dans Claude Code, le lead approuve le plan d'un teammate sans le relire. [mozannar-2025-magenticui, claudecode-agentteams — C]
7. **Les plateformes convergent :** subagents en étoile, profondeur bornée (1 à 3 niveaux), messages courts, rapports d'agents sans autorité. Les agent teams de Claude Code restent expérimentales. A2A v1.0 (2026-03) sert les échanges entre organisations, pas le partage de contexte dans un projet. [claudecode-subagents, claudecode-agentteams, codex-subagents, opencode-agents, a2a-protocol — C]

## Approches

| Approche | Principe | Preuves | Limites |
|---|---|---|---|
| Agent seul + état externe | Un contexte ; progression dans des fichiers | Référence de base [anthropic-2025-harness] | Saturation sur les longues tâches |
| Orchestrateur → workers | Délégation, retour de résumés | +90 % en recherche, chiffre éditeur [anthropic-2025-multiagent] | ~15× tokens ; peu adapté au code couplé |
| Un écrivain + agents conseil | Les autres agents relisent, conseillent, n'écrivent pas | Revue agent contre agent, chiffre éditeur [cognition-2026-multiagents] | Données éditeur |
| Planners / workers / judge | Workers indépendants, redémarrages périodiques | Grands chantiers autonomes, chiffres éditeur [cursor-2026-scaling] | Qualité non évaluée indépendamment |
| Pairs + état partagé | Coordination par fichier et verrous | 20 agents au débit de 2 ou 3 [cursor-2026-scaling] ; −30 % [khatua-2026-cooperbench] | Contention, aversion au risque |
| Pipeline de rôles (SOP) | PM → archi → dev → QA | Positif en 2023 [hong-2024-metagpt] ; neutre ou négatif en 2026 [teambench-2026] | Coût des handoffs, perte d'information |
| Blackboard / pub-sub | Tableau partagé, abonnements par rôle | Préprints hors génie logiciel [blackboard-2025] | Aucune évaluation en génie logiciel |
| Mémoire transactive | Annuaire « qui sait quoi » + dépôt partagé | Préprints 2026 [matm-2026] | Embryonnaire |

## Tensions

- **Traces complètes ou résumés ?** Cognition (2025) partage les traces complètes, Anthropic ne transmet que des résumés. Cognition (2026) réconcilie les deux : plusieurs agents contribuent, un seul écrit.
- **Valeur des rôles et force du modèle.** L'équipe aide quand l'agent seul peine et nuit quand il réussit déjà [teambench-2026, kim-2025-scaling]. Le bénéfice des rôles se réduit à mesure que les modèles progressent (voir [A6](a6-perennite.md)).

## Apports des sciences des organisations

Ces analogies sont étayées indirectement ; elles n'ont pas été testées sur des agents, sauf la mémoire transactive (préprints).

| Concept | Transposition |
|---|---|
| Mémoire transactive [wegner-1987] | Annuaire « qui sait quoi », externalisé dans des fichiers puisque les agents oublient entre sessions |
| Team Topologies [skelton-2019] | Charge cognitive ≈ budget de contexte. X-as-a-Service ≈ sous-agent sous contrat ; collaboration ≈ agent teams (coûteux) ; facilitating ≈ agent conseil |
| Loi de Brooks | Coûts de coordination mesurés (constat 1) ; l'« équipe chirurgicale » ≈ un écrivain assisté |
| Loi de Conway | Un pipeline calqué sur l'organigramme PM → dev → QA reproduit ses silos |

## Pour le POC

- **Distinguer deux niveaux.** Les rôles du projet (tenus par des humains assistés d'agents) partagent un état. Les agents, eux, se découpent par contexte. H1 est révisée en ce sens dans la [problématique](../0-cadrage/problematique.md).
- **À tester :** un état de projet externe servi en vues par rôle, contre la messagerie libre. Aucune preuve n'existe encore ; c'est une contribution possible.
- **Statuts dérivés de signaux vérifiables** (tests, merge) plutôt que déclarés. Les agents laissent des statuts périmés et approuvent trop facilement.
- **Mesures :** succès sur critères exécutables, multiplicateur de tokens par rapport à un agent seul, doublons, conflits, fausses approbations, temps humain, échecs classés selon CooperBench et MAST.
- **Questions ouvertes :** comment mesurer la conscience partagée (interroger un agent sur l'état des autres ?), quelle granularité donner aux vues par rôle, où placer les points de contrôle humains.
