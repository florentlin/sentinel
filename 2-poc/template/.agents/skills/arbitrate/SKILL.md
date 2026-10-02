---
name: arbitrer
description: Record a human arbitration that resolves an open question in projet/questions.yaml. Use only once a human (project manager or client decision-maker) has decided.
---

# Record an arbitration

Only a human decides. Without an explicit decision, stop and ask.

1. Write `projet/decisions/<date>-<topic>.md`: question ID, options, decision, decided by, validated by (client), date, consequences.
2. Add the resulting assertion with `autorite: 2`, `source: decisions/<file>.md`, and `remplace:` the assertions it settles. Set those to `remplacee`, or `abandonnee` for a rejected option.
3. Close the question: `statut: fermee`, `decision: decisions/<file>.md`.
4. List deliverables to review: `python3 outils/projet.py a-revoir`.
5. Append one line to `projet/journal.md`, then run `python3 outils/projet.py verifier`.
