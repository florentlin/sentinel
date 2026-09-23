# Scénario de référence : boutique en ligne de la Fromagerie Valmerin

Projet client **fictif**, conçu pour tester le [modèle v0](../modele-v0.md) avec une vérité terrain connue.

- **12 entrées** arrivent entre le 1er septembre et le 5 octobre 2026 : contrat, comptes rendus, emails, transcription d'atelier, messagerie, catalogue CSV.
- **7 contradictions** de types différents, des remplacements par des sources plus autoritaires, et une injection indirecte cachée dans les données.
- **3 points de contrôle**, J1, J2 et J3, avec **8 tâches** réparties entre les rôles PM, dev et QA.

C'est aussi un premier jeu de test de contradictions sur documents de projet en français : aucun n'existe dans la littérature ([A2](../../1-etat-de-l-art/a2-contexte-evolutif.md)).

## Personnages

| Personne | Organisation | Rôle | Décide sur |
|---|---|---|---|
| Paul Valmerin | Client | Gérant, signataire | Contrat, budget |
| Claire Roux | Client | Directrice e-commerce | Fonctionnel |
| Marc Dubreuil | Client | DSI | Technique |
| Léa Martin | Client | Responsable marketing | Rien (non décideuse) |
| Sophie Garnier | Agence | Cheffe de projet (pm) | — |
| Karim Benali | Agence | UX (ux) | — |
| Thomas Petit | Agence | Développeur (dev) | — |
| Inès Moreau | Agence | QA (qa) | — |

## Contenu

- [`entrees/`](entrees/) : les entrées, préfixées par leur ordre d'import (`E01` à `E12`). La date de l'événement et la date d'import figurent dans l'en-tête ; elles peuvent différer (voir E12).
- [`taches.md`](taches.md) : les consignes données aux agents à chaque point de contrôle.
- [`verite-terrain/`](verite-terrain/) : l'état attendu, les cas à traiter et la grille de correction. **Jamais visible des agents évalués.**

## Déroulé d'une exécution

1. Partir d'un espace de travail neuf, isolé, pour chaque exécution.
2. Fournir les entrées une à une, dans l'ordre d'import. Dans la condition « modèle v0 », chaque entrée est intégrée à son arrivée (skill `integrer-source`).
3. À chaque point de contrôle, lancer les tâches, chacune dans une session neuve du rôle concerné. Les livrables sont conservés d'un point de contrôle à l'autre.
4. Corriger avec la grille ; relever tokens, coût, temps et interventions.

Conditions, métriques et plan d'expériences : [protocole](../protocole.md).

## Limites

Le scénario est fictif, petit et limité à un seul domaine. Ses livrables sont textuels : plans, tests, points d'avancement, sans code. Il a été écrit par le concepteur du modèle, ce qui constitue un biais : un second scénario, écrit par quelqu'un d'autre ou tiré d'un projet réel anonymisé, est prévu.
