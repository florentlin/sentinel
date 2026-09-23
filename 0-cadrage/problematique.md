# Problématique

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

## Hypothèses de travail

À confirmer ou réfuter par l'état de l'art, puis par le POC.

- **H1 (QR1)** — Un état de projet partagé, structuré et en ajout seul, consulté via des vues par rôle, suffit à la coordination pour un coût de contexte très inférieur au partage d'historiques.
- **H2 (QR2)** — Des assertions datées et sourcées, avec remplacement explicite, réduisent les erreurs dues aux contradictions par rapport à l'accès aux documents bruts.
- **H3 (QR3)** — Des fichiers conventionnels (AGENTS.md, skills, MCP) couvrent l'essentiel ; les spécificités de plateforme restent des adaptateurs optionnels.
- **H4 (QR4, QR5)** — Router chaque tâche vers le modèle et l'effort adaptés réduit le coût sans perte de qualité ; les décisions de contrôle (router, relancer, escalader, arrêter) peuvent être confiées à des modèles légers.
- **H5 (QR6)** — La valeur d'un composant de harness décroît, jusqu'à devenir négative, avec la capacité du modèle : chaque composant se justifie par ablation, rejouée à chaque nouveau modèle.
- **H6 (QR8)** — La spécialisation par typologie de projet relève de connaissances (gabarits, glossaires, checklists) plutôt que de workflows distincts.

## Forme envisagée

Hypothèse de travail. Trois couches, de la plus durable à la plus périssable :

| Couche | Contenu | Durée de vie |
|---|---|---|
| Connaissance projet | Faits datés et sourcés, décisions, glossaire, état d'avancement | Le projet |
| Protocoles | Coordination des rôles, intégration des nouvelles informations, arbitrage des contradictions | Plusieurs générations de modèles |
| Adaptateurs | Spécificités plateforme et modèle : skills, hooks, subagents, prompts | Jusqu'au prochain modèle |

## Périmètre

- **Inclus** : projets clients ; agents de code et de production documentaire ; équipes mixtes humains-agents.
- **Exclu pour l'instant** : entraînement et fine-tuning de modèles ; agents déployés en production chez le client.
