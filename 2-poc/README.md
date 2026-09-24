# POC

État au 2026-09-24 : conçu, pas encore exécuté. Il attend le choix des modèles, des plateformes et du budget ([protocole](protocole.md#à-décider-avant-de-lancer)).

| Fichier | Contenu |
|---|---|
| [`modele-v0.md`](modele-v0.md) | Spécification du modèle : principes, trois couches, adaptateurs, routage de départ |
| [`gabarit/`](gabarit/) | Le modèle prêt à l'emploi : `projet/`, skills (`.agents/skills/`), `outils/projet.py`, `AGENTS.md` |
| [`registre-hypotheses.md`](registre-hypotheses.md) | L'hypothèse derrière chaque composant et son résultat d'ablation |
| [`protocole.md`](protocole.md) | Conditions, expériences E1 à E7, mesures, procédure |
| [`scenario/`](scenario/) | Projet fictif : 12 entrées, 7 contradictions, 3 points de contrôle, vérité terrain |
| [`capture/`](capture/) | Banc qui enregistre ce que chaque CLI envoie au modèle (E3) |

## Vérifications déjà faites

- `projet.py verifier` accepte la solution de référence du scénario : 47 assertions, 4 questions, aucune erreur.
- `projet.py vue --date` restitue les états attendus à J1 et J2.
- `projet.py a-revoir` repère les livrables qui citent une assertion remplacée.
- Le gabarit est chargé par Claude Code 2.1.281, Codex 0.156.1 et OpenCode 1.18.32 : `AGENTS.md` et les 5 skills, via le lien `.claude/skills` pour Claude Code ([capture](capture/README.md), 2026-09-24).

## Limites connues

- La vue datée (`--date`) utilise les statuts actuels ; l'historique exact vient de git.
- Sous Windows, un clone sans `core.symlinks` transforme le lien `.claude/skills` en fichier texte : Claude Code ne voit alors aucun skill. Copier le dossier dans ce cas.
- Le scénario et le modèle ont le même auteur (voir [scénario, limites](scenario/README.md#limites)).
