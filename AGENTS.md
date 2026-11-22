# AGENTS.md

Research repo: how to work efficiently with AI agents on projects. Phases: state of the art → POC → paper.

## Layout
- `0-framing/`: research questions, scope, methodology, glossary. No hypotheses.
- `1-state-of-the-art/`: one synthesis per research question (`rqN-*.md`), `security.md`, `tools.md`, `sources.md`, `models.md` (frontier model releases). Raw notes in `1-state-of-the-art/notes/<date>/`. The cross-cutting synthesis ends with the hypotheses.
- `2-poc/`: rebuilt step by step after the state of the art ([0007](decisions/0007-reframing-and-clean-up.md)).
- `decisions/`: ADRs `NNNN-slug.md`, with Context, Decision, Alternatives considered, Consequences.
- Tag `v0-design-2026-10-03`: superseded POC design (model v0, scenario, decisions 0002, 0003, 0005). Not current: read it only when asked. Never put its `2-poc/scenario/ground-truth/` in the context of an agent under evaluation.
- `reviews/<date>/<cli>-<model ID>/`: challenge reports written by `tools/challenge.py`, with the commit and harness version they reviewed; removed once a decision distills them.
- `tools/check_repo.py`: link and source checks; run it before committing. `tools/challenge.py`: challenge of the documents by isolated headless sessions.
- `CLAUDE.md` imports this file.

## Writing
- Everything in English: docs, code, identifiers.
- Concise and direct. No filler, no repetition: link instead of restating.
- Absolute dates (YYYY-MM-DD). The field changes monthly: date every finding and decision.
- Terms as defined in `0-framing/glossary.md`.

## Sources
- In syntheses, back every factual claim with a key from `1-state-of-the-art/sources.md`; register new sources there (date, type, evidence level A–D).
- Never cite a source you have not read. A registry entry that was not re-read says so and cannot carry a finding on its own. Flag vendor claims.
- Contradictions: keep both versions, dated and sourced. If a choice is needed, record it in `decisions/`.

## Experiments
- Any change inside this repository is allowed, except: `1-state-of-the-art/notes/` and `reviews/` are snapshots, never edited (a snapshot distilled into a decision may be removed, under a tag that keeps it); test material (answer sheets, held-out tasks) is frozen once a batch starts.
- Test every artifact (skill, benchmark, script) as soon as it is created, before building the next one.
- Before each batch, commit, tag and push its plan: tasks, configurations, power analysis, decision rule.
- Third-party plugins, skills, tools and packages: read their source (instructions, scripts, hooks, MCP servers) before installing them; install them in `sandbox/` (git-ignored) or at project scope, never in user-level configuration; record what they load (the capture bench of tag `v0-design-2026-10-03`, to rebuild in Python); remove them after the test; record what was tested in `1-state-of-the-art/notes/<date>/`.
- Test material and held-out sets never go on the documentation site.

## Maintenance
- `1-state-of-the-art/notes/` are snapshots: add a new dated folder, don't rewrite.
- When updating a synthesis, update its review date.
- Tag each milestone with its date: `framing-<date>`, `sota-<date>`.
- Each new frontier model (Anthropic, OpenAI, or a vendor of the low-cost models) goes into `1-state-of-the-art/models.md` and triggers `tools/challenge.py` on the latest tag; new points become decisions.
- Keep rule files minimal. This file is the single source; platform files (`CLAUDE.md`…) only import it.
