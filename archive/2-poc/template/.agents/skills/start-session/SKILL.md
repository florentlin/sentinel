---
name: start-session
description: Start a work session in a project role (pm, ux, dev, qa) by loading only what that role needs from project/. Use at the beginning of any task on the project.
---

# Start a session

1. Read your line in `project/roles.md`: what you own, whom to ask.
2. Read `project/state.md`.
3. Read what changed since your last session: `python3 tools/project.py log --since <date>`.
4. Read your view: `python3 tools/project.py view --role <role>`. It lists the active assertions for your role and the open questions that concern you.
5. Open other files only when the task needs them. Read `project/sources/` only to check the passage behind an assertion.
