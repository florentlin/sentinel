# 0002 — Model v0: three layers on standard files

- Date: 2026-09-23
- Status: accepted (owner, 2026-10-03)

## Context

The state of the art converges: isolate contexts and share artifacts; separate the durable from the perishable; favor standard files, as tools change quickly ([synthesis](../1-state-of-the-art/README.md)).

## Decision

1. Three layers: project knowledge (`project/`), protocols (skills), per-tool adapters ([model v0](../2-poc/model-v0.md)).
2. Knowledge is stored as YAML assertions, with a validity date and an authority; the recording date comes from git. No vector database or graph in v0.
3. Skills are in Agent Skills format, in `.agents/skills/`, with a `.claude/skills` link for Claude Code (verified in 2.1.281; only per-skill links are documented).
4. Checks are delegated to a deterministic script (`project.py`) rather than to instructions.

## Consequences

- The model is human-readable, versioned and portable.
- Queries by date are approximate (current statuses); YAML depends on PyYAML.
- Each component has a hypothesis in the [register](../2-poc/hypothesis-register.md) and can be removed after ablation.
