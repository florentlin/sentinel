# Méthodologie

## Phases

| Phase | Livrable | Critère de sortie |
|---|---|---|
| 1. État de l'art | Synthèse par axe, catalogue d'outils, registre des sources | Chaque QR a ses constats, options et questions ouvertes ; hypothèses révisées |
| 2. POC | Dispositif minimal et expérimentations | Hypothèses testées selon le protocole ci-dessous |
| 3. Papier | Documentation rigoureuse | Relecture croisée ; résultats reproductibles |

## Sources et niveau de preuve

| Niveau | Type |
|---|---|
| A | Publication évaluée par les pairs |
| B | Preprint, benchmark public, recherche indépendante |
| C | Éditeur : blog, documentation, rapport technique — informatif mais intéressé |
| D | Communauté, presse, retour d'expérience |

Un constat qui ne repose que sur des sources C ou D est signalé comme tel.

## Protocole d'évaluation (prévisionnel)

- **Scénario de référence** : projet fictif réaliste — plusieurs rôles, flux d'entrées client (comptes rendus, documents hétérogènes) avec contradictions injectées volontairement, donc vérité terrain connue.
- **Variables** : modèle, plateforme, niveau de harness (aucun, léger, complet), effort de raisonnement.
- **Métriques** : réussite et qualité (tests, grille), tokens, coût, temps mur, interventions humaines, contradictions détectées, informations obsolètes utilisées.
- **Plan** : ablation composant par composant ; répétitions pour mesurer la variance ; protocole rejouable à chaque nouveau modèle.

## Principes

- Le domaine change chaque mois : tout constat est daté ; l'état de l'art est revu à chaque sortie majeure.
- Le repo est son propre premier terrain : ses conventions appliquent les hypothèses étudiées.
