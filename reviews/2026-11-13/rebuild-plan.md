# Independent rebuild — plan

Date: 2026-11-13 · Tag: `rebuild-2026-11-13` · Reviewed state: tag `framing-2026-11-12`

## Purpose

Two models rebuild the work from a brief that states only the goals, without seeing this repository, up to their own state of the art. Their framing and state of the art are then compared with ours, to challenge framing 2.0 and the state of the art.

## Configurations

| Rebuild | Harness | Model | Effort | Limits |
|---|---|---|---|---|
| Fable | Claude Code 2.1.318 | `claude-fable-5-2` | `max` | No cost cap. 20 resumes. A usage limit waits for the next window, up to 48 times. |
| Codex | Codex CLI 0.163.0 | `gpt-6.1-sol` or `gpt-6-astra` | `max` | $150 API-equivalent, from the prices read on 2026-11-13 in [`tools/rebuild.py`](../../tools/rebuild.py). 10 resumes. |

The Codex model is chosen after a pilot with `gpt-6-astra`, at the effort of the `gpt-6.1-sol` pilot (`xhigh`). The choice is recorded in `codex-model.md`, in this folder, before the Codex rebuild starts.

## Brief

`BRIEF` in [`tools/rebuild.py`](../../tools/rebuild.py) at this tag, with a floor of 10 sources per core question and no limit on the number of questions. Each sandbox holds it as `brief.md`.

## Isolation

| Item | Fable | Codex |
|---|---|---|
| Sandbox | A folder outside the repository | A folder outside the repository |
| User configuration | `--safe-mode`: no `CLAUDE.md`, plugins, hooks or skills of the profile | `--ignore-user-config`; the profile's skills stay visible (owner's choice, 2026-11-13) |
| Memory | None written (checked in the pilot) | `features.memories=false` (checked in the pilot) |
| Files | `--restricted`: file tools confined to the sandbox, no shell | Writes confined to the sandbox (`workspace-write`). Reads are not confined: the brief forbids other folders, and each run log is scanned for the repository's path. |
| Tools | Files, web search and fetch, sub-agents | Shell, web search, sub-agents |

## Completion criteria

Checked by `check()` in [`tools/rebuild.py`](../../tools/rebuild.py). While one fails, the session is resumed with the list of failures.

- `framing.md` defines research questions `RQn`, at least one marked core.
- One synthesis `sota/RQn.md` per question, of at least 600 words; at most 20% of its paragraphs without a citation.
- Every citation resolves to a row of `sources.md` marked read; each row has a URL, a date, a level A to D.
- Each core question cites at least 10 sources read, including one of level A or B, or states that none was found.
- `sota/README.md` ends with hypotheses `Hn`, each citing a source or a finding.
- `search-log.md` holds at least 3 dated searches per question; `decisions.md` is not empty.

## Stages

| Stage | Content | Ends when |
|---|---|---|
| 1. Rebuild | Framing, then state of the art | Every criterion passes |
| 2a. Self-review | Fresh sessions of the same model family challenge each document; the rebuild fixes or justifies every blocking and major point. A fresh session re-reads the sources behind 20 random claims; above 10% mismatch, fixes and a new sample. | No blocking point remains; the spot-check passes |
| 2b. Comparison | A fresh Fable session and a fresh Codex session each compare three sides: ours (tag `framing-2026-11-12`: `0-framing/`, `1-state-of-the-art/`, `decisions/`), Fable's and Codex's. Output: topic, each side, evidence, verdict, action. | Every item of each side is covered; a second pass checks the verdicts |
| 3. Triage | Owner and author go through the differences | Decisions recorded |

Stage 2 tools are built and tested while stage 1 runs.

## Pilots

| Pilot | Date | Result |
|---|---|---|
| [Fable 5.2](../2026-11-12/pilot-claude-fable-5-2/) | 2026-11-12 | One run; 41.5 min; $11.11 API-equivalent; 73 sources read |
| [Codex, `gpt-6.1-sol`](pilot-codex-gpt-6.1-sol/) | 2026-11-13 | One run; 10.2 min; about $0.91 API-equivalent; 18 sources read |

## Outputs

Each rebuild is copied to `reviews/<date>/rebuild-<cli>-<model ID>/` at the end of each stage, with its run log (`runs.json`).
