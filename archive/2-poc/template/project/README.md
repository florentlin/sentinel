# <Project>

<!-- One sentence: what the project is. -->

## Stakeholders

| Person | Organization | Role | Decides on |
|---|---|---|---|
| | Client | | |
| | Agency | | |

## Source hierarchy

Rank 1 = strongest authority. Adjust to how this client validates.

1. Contract, signed amendment
2. Arbitration validated by the client (`decisions/`)
3. Specification validated by the client
4. Minutes validated by the client
5. Email from a client decision-maker
6. Unvalidated minutes, email from a non-decision-maker
7. Oral, chat, raw transcript

**Supersession rule:** an assertion supersedes another only if it is more recent (event date) **and** of equal or higher authority. Otherwise: open question. An older source imported late supersedes nothing.

## Files

`roles.md` directory · `state.md` state per role · `log.md` events · `assertions.yaml` knowledge · `questions.yaml` conflicts · `decisions/` arbitrations · `glossary.md` project language · `sources/` dated inputs, never edited.
