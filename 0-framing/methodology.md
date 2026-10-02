# Méthodologie

## Phases

| Phase | Livrable | Critère de sortie |
|---|---|---|
| 1. État de l'art | Synthèse par axe, catalogue d'outils, registre des sources | Chaque QR a ses constats, options et questions ouvertes ; hypothèses révisées |
| 2. POC | Modèle v0, scénario de référence, expérimentations | Hypothèses testées selon le protocole ci-dessous |
| 3. Papier | Documentation rigoureuse | Relecture croisée ; résultats reproductibles |

## Sources et niveau de preuve

| Niveau | Type |
|---|---|
| A | Publication évaluée par les pairs |
| B | Préprint, benchmark public, données ouvertes, recherche indépendante |
| C | Source officielle non évaluée : documentation ou blog d'éditeur (intéressé), régulateur, fondation, texte officiel |
| D | Communauté, presse, retour d'expérience |

Un constat qui ne repose que sur des sources C ou D est signalé comme tel. Un chiffre lu seulement dans un résumé de moteur de recherche est vérifié dans la source primaire avant d'entrer dans le papier.

## Protocole d'évaluation

Détail et plan d'expériences dans le [protocole du POC](../2-poc/protocol.md). Fondements : [A7](../1-state-of-the-art/a7-evaluation.md).

- **Tâches** : scénario de référence fictif ([`2-poc/scenario/`](../2-poc/scenario/)) avec vérité terrain, puis 20 à 50 tâches issues de vrais tickets, anonymisées.
- **Conditions appariées** : une seule variable change à la fois ; modèle et effort fixés ; ablation d'un composant à la fois.
- **Essais** : 3 à 5 par tâche et par condition ; réussite au premier essai et stabilité sur k essais ; intervalles de confiance sur des différences appariées. Un écart de moins de 3 points est traité comme du bruit.
- **Métriques** : succès, coût par tâche réussie (et p90), tokens (part fixe et part cachée), temps réel, interventions humaines, erreurs dues à l'information (contradiction non vue, information périmée utilisée).
- **Correction** : correcteurs déterministes d'abord. Un LLM juge peut compléter, calibré contre des notations humaines et avec une option « inconnu ». Une part des cas est contrôlée à la main.
- **Rejeu** : la suite est rejouée à chaque nouveau modèle ou version majeure d'outil.

## Principes

- Le domaine change chaque mois : tout constat est daté ; l'état de l'art est revu à chaque sortie majeure.
- Chaque composant du modèle est une hypothèse, consignée dans un registre (hypothèse, date, modèle, résultat d'ablation) et réévaluée.
- Aucune donnée client réelle n'entre dans le repo ; le scénario de référence est fictif.
- Le repo est son propre premier terrain : ses conventions appliquent les hypothèses étudiées.
