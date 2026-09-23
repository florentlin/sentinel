# POC

État au 2026-09-23 : conçu, pas encore exécuté. Il attend le choix des modèles, des plateformes et du budget ([protocole](protocole.md#à-décider-avant-de-lancer)).

| Fichier | Contenu |
|---|---|
| [`modele-v0.md`](modele-v0.md) | Spécification du modèle : principes, trois couches, adaptateurs, routage de départ |
| [`gabarit/`](gabarit/) | Le modèle prêt à l'emploi : `projet/`, skills (`.agents/skills/`), `outils/projet.py`, `AGENTS.md` |
| [`registre-hypotheses.md`](registre-hypotheses.md) | L'hypothèse derrière chaque composant et son résultat d'ablation |
| [`protocole.md`](protocole.md) | Conditions, expériences E1 à E7, mesures, procédure |
| [`scenario/`](scenario/) | Projet fictif : 12 entrées, 7 contradictions, 3 points de contrôle, vérité terrain |

## Vérifications déjà faites

- `projet.py verifier` accepte la solution de référence du scénario : 47 assertions, 4 questions, aucune erreur.
- `projet.py vue --date` restitue les états attendus à J1 et J2.
- `projet.py a-revoir` repère les livrables qui citent une assertion remplacée.

## Limites connues

- La vue datée (`--date`) utilise les statuts actuels ; l'historique exact vient de git.
- Il n'est pas encore vérifié que Claude Code suit le lien symbolique `.claude/skills` vers `.agents/skills`.
- Le scénario et le modèle ont le même auteur (voir [scénario, limites](scenario/README.md#limites)).
