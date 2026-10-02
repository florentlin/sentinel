# 0001 — Repo structure and conventions

- Date: 2026-09-23
- Status: accepted; item 2 superseded by [0004](0004-english-everywhere.md)

## Context

Research repo created empty. Human and agent contributors, on several platforms. A field that changes monthly.

## Decision

1. Organization by phase: `0-framing`, `1-state-of-the-art`, `2-poc`, `3-paper`; decisions in `decisions/`.
2. Documentation in French. AI rules (`AGENTS.md`) in English: standard format, more compact in tokens.
3. `AGENTS.md` is the single source of rules; `CLAUDE.md` imports it (`@AGENTS.md`).
4. Central source registry, with evidence level A–D ([methodology](../0-framing/methodology.md)).
5. Dated research notes, never rewritten (`notes/<date>/`); living syntheses, dated at each review.

## Consequences

- The repo applies to itself the principles it studies — single source, traceability, dating — and serves as a first testbed for observation.
- A new platform only requires an import file, if it does not read `AGENTS.md` natively.
