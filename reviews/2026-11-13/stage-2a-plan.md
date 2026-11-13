# Independent rebuild — stage 2a plan

Date: 2026-11-13 · Plan: [rebuild-plan.md](rebuild-plan.md) · Tag: `rebuild-2a-2026-11-13`

## Stage 1 results

Each rebuild passed every completion check on its first run. Copies: [rebuild-claude-fable-5-2/](rebuild-claude-fable-5-2/), [rebuild-codex-gpt-6-astra/](rebuild-codex-gpt-6-astra/), each with its `runs.json`.

| | Fable 5.2 | Codex `gpt-6-astra` |
|---|---|---|
| Research questions | 6, 4 of them core | 4, 3 of them core |
| Sources read | 84 of 89: A 23, B 33, C 24, D 4 | 43 of 43: A 11, B 23, C 9 |
| Read sources cited per core question | 22 to 26 | 12 to 13 |
| Hypotheses | 15 | 8 |
| Sub-agents | 41 | 3 |
| Duration | 5.0 h, including about 3.5 h of standby | 22 min |
| Cost, API-equivalent | $16.81 | $32.25, of which $22.47 for sub-agents |
| Repository path in the run logs | none | none |

## Configuration

| | Fable | Codex |
|---|---|---|
| Critics and checker | `claude-fable-5-2`, effort `max` | `gpt-6-astra`, effort `max` |
| Responses | The rebuild session, resumed | The rebuild session, resumed |
| Cost limit | None | $150 for stages 1 and 2a together |
| Usage limit | Wait for the next window | Wait for the window reset; stop before drawing on credits |

## Steps

| Step | Rule | Ends when |
|---|---|---|
| Critique | One critic per unit (`framing`, `README`, `sources`, each `RQn`), 15 points at most, 3 in parallel. The rebuild fixes or justifies each blocking and major point in `decisions.md`; the completion checks run after each response. | A round from the second on finds no blocking point; 4 rounds at most |
| Spot-check | 20 cited claims drawn from `sota/` (seed 20261113); a checker reads the cited sources. Above 10% of mismatches, unreachable sources excluded, the rebuild fixes them and a new sample is drawn. | 10% or less; 3 samples at most |

Commands: `tools/review_rebuild.py critique`, then `tools/review_rebuild.py spotcheck`, with `--max-cost 150` for Codex. Each rebuild is copied again at the end of stage 2a.
