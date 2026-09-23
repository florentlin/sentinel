# Glossaire

| Terme | Définition |
|---|---|
| Agent | LLM qui agit en boucle avec des outils (lire, écrire, exécuter) vers un objectif. |
| Harness | Couche logicielle qui fait d'un modèle un agent : boucle, outils, prompt système, gestion du contexte. Ex. Claude Code, Codex, OpenCode. |
| Surcouche | Workflows, rôles et prompts ajoutés au-dessus d'un harness. Ex. OmO, BMAD, Spec Kit. |
| Rôle | Responsabilité dans le projet (chef de projet, dev, QA…), tenue par un humain ou un agent. |
| Contexte | Ce que le modèle voit à un instant : instructions, historique, résultats d'outils, fichiers. Borné par la fenêtre de contexte. |
| Context engineering | Choix de ce qui entre dans le contexte : sélection, compression, isolation. |
| Context rot | Dégradation des performances quand le contexte s'allonge ou se charge de bruit. |
| Compaction | Résumé du contexte pour prolonger une session. |
| Sous-agent | Agent lancé par un autre, avec son propre contexte ; renvoie un résultat condensé. |
| Orchestrateur | Agent ou programme qui découpe, délègue et assemble. |
| Effort de raisonnement | Budget de réflexion alloué au modèle ; paramètre propre à chaque fournisseur. |
| Routage | Choix du modèle ou de l'effort selon la tâche. |
| Modèle de décision | Modèle qui renvoie des valeurs typées et des scores de confiance plutôt que du texte. Ex. Jev. |
| Skill | Dossier d'instructions et de ressources chargé par l'agent à la demande. |
| MCP | Model Context Protocol : standard de connexion des agents aux outils et aux données. |
| AGENTS.md | Fichier d'instructions pour agents de code, lu nativement par la plupart des plateformes. |
| Assertion | Fait daté et sourcé, qu'une assertion plus récente peut remplacer. |
| ADR | Architecture Decision Record : trace d'une décision, de son contexte et de ses conséquences. |
| Ablation | Retrait d'un composant pour mesurer sa contribution. |
| Niveau de preuve | Fiabilité d'une source, de A à D (voir [méthodologie](methodologie.md)). |
