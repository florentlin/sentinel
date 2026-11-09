# 0004 — English everywhere

- Date: 2026-10-02
- Status: accepted (project owner, review of 2026-10-02)

## Context

Decision [0001](0001-structure-and-conventions.md) kept the documentation in French and the AI rules in English. On 2026-10-02 the project owner confirmed English for the AI rules and moved all work to English.

## Decision

1. Everything is in English: documentation, AI rules, code, identifiers, paths. This supersedes item 2 of 0001.
2. Existing content was translated on 2026-10-02 by agents, with structural checks (tables, links, URLs and dates identical to the originals). The French versions remain in git history, up to commit 2c2e8ab.
3. The template's schema, commands and skills were renamed (`projet/` → `project/`, `vue` → `view`, `integrer-source` → `integrate-source`…). On the scenario's reference solution, the English tool returns the same views as the French one.

## Consequences

- Research notes (`notes/`) were translated despite the "never rewritten" rule of 0001: translation only, content unchanged.
- The scenario was translated before any run; the preregistration of [0003](../archive/decisions/0003-fictional-scenario-and-preregistration.md) applies to the English version. The agency's real projects are in French: input language becomes a variable to check with the second scenario.
