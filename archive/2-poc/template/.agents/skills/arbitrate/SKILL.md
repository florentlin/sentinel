---
name: arbitrate
description: Record a human arbitration that resolves an open question in project/questions.yaml. Use only once a human (project manager or client decision-maker) has decided.
---

# Record an arbitration

Only a human decides. Without an explicit decision, stop and ask.

1. Write `project/decisions/<date>-<topic>.md`: question ID, options, decision, decided by, validated by (client), date, consequences.
2. Add the resulting assertion with `authority: 2`, `source: decisions/<file>.md`, and `supersedes:` the assertions it settles. Set those to `superseded`, or `abandoned` for a rejected option.
3. Close the question: `status: closed`, `decision: decisions/<file>.md`.
4. List deliverables to review: `python3 tools/project.py to-review`.
5. Append one line to `project/log.md`, then run `python3 tools/project.py check`.
