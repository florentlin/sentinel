# Glossaire

| Terme | Définition |
|---|---|
| Agent | LLM qui agit en boucle avec des outils (lire, écrire, exécuter) vers un objectif. |
| Harness | Couche logicielle qui fait d'un modèle un agent : boucle, outils, prompt système, gestion du contexte. Ex. Claude Code, Codex, OpenCode. |
| Surcouche | Workflows, rôles et prompts ajoutés au-dessus d'un harness. Ex. OmO, BMAD, Spec Kit. |
| Béquille | Composant qui compense une faiblesse supposée du modèle : consigne de comportement, planification ou vérification imposée, persona. Périssable. |
| Environnement | Composant qui donne au modèle de quoi agir et se vérifier : outils, tests, sandbox, état, connaissance projet. Durable. |
| Rôle | Responsabilité dans le projet (chef de projet, dev, QA…), tenue par un humain assisté d'agents. Distinct du découpage des agents, qui se fait par contexte. |
| Contexte | Ce que le modèle voit à un instant : instructions, historique, résultats d'outils, fichiers. Borné par la fenêtre de contexte. |
| Context engineering | Choix de ce qui entre dans le contexte : sélection, compression, isolation. |
| Context rot | Dégradation des performances quand le contexte s'allonge ou se charge de bruit. |
| Compaction | Résumé du contexte pour prolonger une session. |
| Cache de prompt | Réutilisation d'un préfixe de contexte identique d'une requête à l'autre, facturée environ 10 fois moins cher. |
| Sous-agent | Agent lancé par un autre, avec son propre contexte ; renvoie un résultat condensé. |
| Orchestrateur | Agent ou programme qui découpe, délègue et assemble. |
| Effort de raisonnement | Budget de réflexion alloué au modèle ; paramètre propre à chaque fournisseur. |
| Routage | Choix du modèle ou de l'effort selon la tâche. |
| Modèle de décision | Modèle qui renvoie des valeurs typées et des probabilités plutôt que du texte. Ex. Jev. |
| Skill | Dossier d'instructions et de ressources chargé par l'agent à la demande (standard Agent Skills). |
| MCP | Model Context Protocol : standard de connexion des agents aux outils et aux données. |
| AGENTS.md | Fichier d'instructions pour agents de code, lu nativement par la plupart des outils. |
| Assertion | Fait, exigence ou contrainte daté et sourcé, qu'une assertion plus récente et d'autorité au moins égale peut remplacer. |
| Autorité | Rang d'une source dans la hiérarchie déclarée par le projet (contrat, spec validée, compte rendu…). |
| Vue par rôle | Extrait de l'état du projet limité à ce dont un rôle a besoin. |
| ADR | Architecture Decision Record : trace d'une décision, de son contexte et de ses conséquences. |
| Ablation | Retrait d'un composant pour mesurer sa contribution. |
| pass@k, pass^k | Réussite en au moins un essai sur k ; réussite à chacun des k essais (stabilité). |
| Niveau de preuve | Fiabilité d'une source, de A à D (voir [méthodologie](methodologie.md)). |
