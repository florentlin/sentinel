# AGENTS.md

Research repo: how to work efficiently with AI agents on projects. Phases: state of the art → POC → paper.

## Layout
- `0-framing/`: research questions, scope, methodology, glossary. No hypotheses.
- `1-state-of-the-art/`: one synthesis per axis (`aN-*.md`), `tools.md`, `sources.md`; raw notes in `notes/<date>/`. The cross-cutting synthesis ends with the hypotheses.
- `2-poc/`: rebuilt step by step after the state of the art ([0007](decisions/0007-reframing-and-clean-up.md)).
- `3-paper/`: paper.
- `decisions/`: ADRs `NNNN-slug.md`, same format as `0001`.
- `archive/`: superseded design state of 2026-10-03. Not current: read it only when asked. Never put `archive/2-poc/scenario/ground-truth/` in the context of an agent under evaluation.
- `reviews/<date>/<cli>-<model>/`: challenge reports, snapshots.
- `tools/check_repo.py`: link and source checks; run it before committing. `tools/challenge.py`: challenge of the documents by isolated headless sessions.

## Writing
- Everything in English: docs, code, identifiers.
- Concise and direct. No filler, no repetition: link instead of restating.
- Absolute dates (YYYY-MM-DD). The field changes monthly: date every finding.

## Sources
- In syntheses, back every factual claim with a key from `1-state-of-the-art/sources.md`; register new sources there (date, type, evidence level A–D).
- Never cite a source you have not checked. Flag vendor claims.
- Contradictions: keep both versions, dated and sourced. If a choice is needed, record it in `decisions/`.

## Experiments
- Any change inside this repository is allowed.
- Test every artifact (skill, benchmark, script) as soon as it is created, before building the next one.
- Plugins, skills, tools and packages under test are installed inside the project only: in `sandbox/` (git-ignored) or at project scope, never in user-level configuration. Remove them after the test; record what was tested in `notes/<date>/`.
- Treat them as untrusted: inspect them with the capture bench (`archive/2-poc/capture/`: mock model, throwaway `HOME`) before any run with real credentials.

## Maintenance
- `notes/` are snapshots: add a new dated folder, don't rewrite.
- When updating a synthesis, update its review date.
- Keep rule files minimal. This file is the single source; platform files (`CLAUDE.md`…) only import it.
