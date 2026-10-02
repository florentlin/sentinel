# Registre des hypothèses

Chaque composant du [modèle v0](model-v0.md) repose sur une hypothèse. Un composant **béquille** compense une faiblesse supposée du modèle et peut devenir inutile ; un composant **environnement** donne au modèle de quoi agir ou se vérifier ([A6](../1-state-of-the-art/a6-durability.md)). Une ligne est mise à jour après chaque mesure ; un composant sans gain mesuré est retiré.

| Composant | Hypothèse | Nature | Expérience | Résultat |
|---|---|---|---|---|
| `assertions.yaml` + règle de remplacement | Sans filtrage par date et autorité, l'agent reprend des informations périmées ou peu autoritaires | Environnement | E2 | Non mesuré (2026-09-23) |
| Vues par rôle (`projet.py vue`) | La vue du rôle suffit et coûte moins que les documents bruts | Environnement | E1, E2 | Non mesuré |
| `journal.md` | Lire les changements depuis sa dernière session suffit à savoir ce que font les autres | Environnement | E1 | Non mesuré |
| `questions.yaml` + arbitrage humain | L'agent ne doit pas trancher un conflit d'autorité | Gouvernance | E2 | Non mesuré |
| Skill `integrer-source` | Sans procédure, l'agent ne distingue pas les types de conflit | Béquille | E2, E5 | Non mesuré |
| Skill `prendre-poste` | Sans consigne, l'agent lit trop ou pas assez | Béquille | E5 | Non mesuré |
| Skill `passer-la-main` | Sans consigne, l'agent ne laisse pas de trace exploitable | Béquille | E1, E5 | Non mesuré |
| Skill `verifier` | Un relecteur à contexte propre trouve des écarts que l'auteur ne voit pas | Béquille | E5 | Non mesuré ; consignes contraires selon le modèle |
| `projet.py verifier` | Des contrôles déterministes évitent les erreurs de structure | Environnement | E5 | Non mesuré |
| `Couvre :` + `projet.py a-revoir` | Sans lien explicite, les livrables qui dépendent d'une information remplacée ne sont pas revus | Environnement | E2 | Non mesuré |
| `AGENTS.md` minimal | Les conventions non déductibles doivent être écrites ; le reste nuit | Environnement | E3, E5 | Non mesuré |
| Adaptateurs : lien `.claude/skills`, `CLAUDE.md` = `@AGENTS.md` | Sans eux, un outil ne charge pas tout le socle | Environnement | E3 | Chargement vérifié le 2026-09-24 ([capture](capture/README.md)) : le lien est nécessaire à Claude Code ; `CLAUDE.md` est facultatif depuis la v2.1.281. Effet sur les tâches non mesuré |
| Routage : modèle de décision pour classer | Un classifieur léger suffit pour les cas tranchés | Économie | E4 | Non mesuré |
| Séparation lecteur / acteur | Casse la trifecta à faible coût d'efficacité | Sécurité | E7 | Non mesuré |
