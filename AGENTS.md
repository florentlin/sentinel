# AGENTS.md

Research repo: how to work efficiently with AI agents on projects. Phases: state of the art → POC → paper.

## Layout
- `0-cadrage/`: research questions QR1–QR9, hypotheses, methodology, glossary.
- `1-etat-de-l-art/`: one synthesis per axis (`aN-*.md`), `outils.md`, `sources.md`; raw notes in `collecte/<date>/`.
- `2-poc/`: model v0 spec, `gabarit/` (template, tested with `outils/projet.py`), protocol, `scenario/` (fictional project), `capture/` (records what each CLI sends to the model). Never put `scenario/verite-terrain/` in the context of an agent under evaluation.
- `3-papier/`: paper.
- `decisions/`: ADRs `NNNN-slug.md`, same format as `0001`.

## Writing
- Docs in French; code, identifiers and this file in English.
- Concise and direct. No filler, no repetition: link instead of restating.
- Absolute dates (YYYY-MM-DD). The field changes monthly: date every finding.

## Sources
- In syntheses, back every factual claim with a key from `1-etat-de-l-art/sources.md`; register new sources there (date, type, evidence level A–D).
- Never cite a source you have not checked. Flag vendor claims.
- Contradictions: keep both versions, dated and sourced. If a choice is needed, record it in `decisions/`.

## Maintenance
- `collecte/` notes are snapshots: add a new dated folder, don't rewrite.
- When updating a synthesis, update its review date.
- Keep rule files minimal. This file is the single source; platform files (`CLAUDE.md`…) only import it.
