# AGENTS.md

Research repo: how to work efficiently with AI agents on projects. Phases: state of the art → POC → paper.

## Layout
- `0-framing/`: research questions RQ1–RQ9, hypotheses, methodology, glossary.
- `1-state-of-the-art/`: one synthesis per axis (`aN-*.md`), `tools.md`, `sources.md`; raw notes in `notes/<date>/`.
- `2-poc/`: model v0 spec, `template/` (tested with `tools/project.py`), protocol, `scenario/` (fictional project), `capture/` (records what each CLI sends to the model). Never put `scenario/ground-truth/` in the context of an agent under evaluation.
- `3-paper/`: paper.
- `decisions/`: ADRs `NNNN-slug.md`, same format as `0001`.
- `tools/check_repo.py`: link and source checks; run it before committing.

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
- Plugins, skills, tools and packages under test are installed inside the project only: in `sandbox/` (git-ignored) or at project scope, never in user-level configuration. Remove them after the test; record what was tested in `notes/<date>/`.
- Treat them as untrusted: inspect them with the capture bench (mock model, throwaway `HOME`) before any run with real credentials.

## Maintenance
- `notes/` are snapshots: add a new dated folder, don't rewrite.
- When updating a synthesis, update its review date.
- Keep rule files minimal. This file is the single source; platform files (`CLAUDE.md`…) only import it.
