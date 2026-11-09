---
name: review-deliverable
description: Review a deliverable (plan, code, tests, content) against the project's active assertions, read-only, with a fresh context. Use before a deliverable goes to human validation.
---

# Review against the project knowledge

Read-only: report, never edit.

1. Get the active assertions in scope: `python3 tools/project.py view --role <role>`.
2. Compare the deliverable with them: missing requirements, contradicted requirements, reliance on superseded or contested assertions, additions nobody asked for.
3. Report each finding with the assertion ID and the passage concerned. Report only what you can support with an assertion.
