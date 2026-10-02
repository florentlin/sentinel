# Problématique

Version 1.1 — 2026-09-24 : v1 révisée après l'[état de l'art](../1-state-of-the-art/README.md), puis ajustée après la vérification des sources (H3, H5, H7).

## Contexte

Projets clients à plusieurs rôles (chef de projet, conception, design, dev, QA…). Les informations arrivent au fil des réunions et des échanges ; la documentation client est abondante, hétérogène, parfois contradictoire. Les agents IA sont efficaces sur des tâches isolées ; l'enjeu est leur efficacité à l'échelle d'un projet.

## Questions de recherche

| QR | Axe | Question |
|---|---|---|
| QR1 | Coordination | Comment des rôles (agents et humains) parallèles ou dépendants restent-ils informés du travail des autres sans dégrader leur propre contexte ? |
| QR2 | Contexte évolutif | Comment transformer un flux d'informations hétérogènes, parfois contradictoires, en connaissance fiable, datée et traçable ? |
| QR3 | Agnosticité | Quel socle reste portable entre Claude Code, Codex, OpenCode et l'API directe ? |
| QR4 | Économie | Quels leviers réduisent tokens, coût et temps à qualité égale ? |
| QR5 | Adaptation aux modèles | Comment doser le harness et l'effort de raisonnement selon le modèle et la tâche ? |
| QR6 | Pérennité | Comment concevoir un dispositif qui reste utile — ou s'efface — quand les modèles progressent ? |
| QR7 | Évaluation | Comment mesurer « travailler efficacement » ? |
| QR8 | Socle et spécialisation | Quel socle commun, et quelle mise en place par typologie de projet ? |
| QR9 | Sécurité et confidentialité | Quelles contraintes imposent les données et projets clients ? |

## Hypothèses

À tester par le POC. Entre parenthèses : ce qui a changé par rapport à la version 0, puis en v1.1.

- **H1 (QR1)** — Les rôles du projet se coordonnent par un état de projet externe (état, journal, annuaire, assertions) servi en vues par rôle ; les agents, eux, sont découpés par contexte, avec un écrivain par zone et une vérification à contexte propre. On obtient ainsi moins d'erreurs d'attente et moins de tokens qu'avec un pipeline de rôles ou une messagerie libre. *(v0 ne distinguait pas rôles du projet et découpage des agents.)*
- **H2 (QR2)** — Des assertions datées, sourcées et hiérarchisées (date de validité × autorité), filtrées avant d'entrer dans le contexte, avec un arbitrage humain des conflits, produisent moins d'erreurs dues aux contradictions et aux informations périmées que l'accès aux documents bruts, même avec 1 M tokens de contexte. *(Ajout de l'autorité et du filtrage préalable.)*
- **H3 (QR3)** — Un socle de fichiers standard (`AGENTS.md`, skills conformes à la spec, MCP) porte tout le fonctionnement ; les adaptateurs par outil se réduisent à des liens et des imports mécaniques, sans logique propre ni règle de sécurité. *(v1.1 : le lien `.claude/skills` est nécessaire à Claude Code, pas seulement ergonomique ([capture](../2-poc/capture/README.md)).)*
- **H4 (QR4, QR5)** — À qualité égale, le coût par tâche réussie baisse surtout grâce à trois leviers : une architecture pensée pour le cache, un audit anti-surcharge des instructions, un effort bas avec escalade sur échec vérifiable. Un modèle de décision léger, calibré sur nos données, tranche les micro-décisions aux extrêmes. *(Leviers précisés et hiérarchisés.)*
- **H5 (QR6)** — Les composants « béquille » (consignes de comportement, orchestration imposée) perdent leur valeur en une ou deux générations de modèles, d'autant plus vite que la tâche est facile pour le modèle, et peuvent devenir nuisibles ; les composants « environnement » (outils, tests, état, connaissance projet) la gardent. Une ablation composant par composant, rejouée à chaque nouveau modèle sur des tâches de difficulté variée, suffit à tenir le dispositif à jour. *(Distinction béquille / environnement ; v1.1 : rôle de la difficulté de la tâche ([A6](../1-state-of-the-art/a6-durability.md)).)*
- **H6 (QR8)** — La spécialisation par typologie de projet relève de connaissances (gabarits, glossaires, checklists, hiérarchie des sources) et du niveau de cérémonie, plutôt que de workflows distincts.
- **H7 (QR9)** — Séparer l'agent qui lit du contenu non fiable de celui qui agit, et isoler l'exécution, coûte peu en efficacité sur les tâches d'agence, y compris quand ce contenu doit déclencher l'action (ticket → modification du code). *(Nouvelle ; v1.1 : ce dernier cas n'est pas résolu dans la littérature ([A9](../1-state-of-the-art/a9-security.md)).)*

QR7 n'a pas d'hypothèse propre : c'est la méthode ([méthodologie](methodology.md)).

## Forme envisagée

Un modèle en trois couches, de la plus durable à la plus périssable. L'état de l'art confirme cette séparation ([A6](../1-state-of-the-art/a6-durability.md)). La spécification se trouve dans le [modèle v0](../2-poc/model-v0.md).

| Couche | Contenu | Durée de vie |
|---|---|---|
| Connaissance projet | Assertions datées et sourcées, décisions, glossaire, état, journal | Le projet |
| Protocoles | Intégrer une source, arbitrer, prendre son poste, passer la main, vérifier | Plusieurs générations de modèles |
| Adaptateurs | Fichiers propres à chaque outil, réglages de modèle et d'effort, skills spécifiques | Jusqu'au prochain modèle ; justifiés par une mesure |

Un pack par typologie de projet s'ajoute aux deux premières couches, sous forme de connaissances (H6).

## Périmètre

- **Inclus** : projets clients ; agents de code et de production documentaire ; équipes mixtes humains-agents.
- **Exclu pour l'instant** : entraînement et fine-tuning de modèles ; agents déployés en production chez le client.
