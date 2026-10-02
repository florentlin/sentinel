# <Projet>

<!-- Une phrase : objet du projet. -->

## Parties prenantes

| Personne | Organisation | Rôle | Décide sur |
|---|---|---|---|
| | Client | | |
| | Agence | | |

## Hiérarchie des sources

Rang 1 = autorité la plus forte. Ajuster à la façon dont ce client valide.

1. Contrat, avenant signé
2. Arbitrage validé par le client (`decisions/`)
3. Spécification validée par le client
4. Compte rendu validé par le client
5. Email d'un décideur client
6. Compte rendu non validé, email d'un non-décideur
7. Oral, chat, transcription brute

**Règle de remplacement :** une assertion en remplace une autre seulement si elle est plus récente (date de l'événement) **et** d'autorité égale ou supérieure. Sinon : question ouverte. Une source plus ancienne importée tardivement ne remplace rien.

## Fichiers

`roles.md` annuaire · `etat.md` état par rôle · `journal.md` événements · `assertions.yaml` connaissance · `questions.yaml` conflits · `decisions/` arbitrages · `glossaire.md` langage du projet · `sources/` entrées datées, jamais modifiées.
