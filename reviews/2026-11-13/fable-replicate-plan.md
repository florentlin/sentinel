# Independent rebuild — Fable replicate

Date: 2026-11-13 · Plan: [rebuild-plan.md](rebuild-plan.md), [stage-2a-plan.md](stage-2a-plan.md) · Tag: `rebuild-fable-r2-2026-11-13` · Choice: the owner

A second Fable rebuild, with the configuration of the first, measures run-to-run variation: which research questions, findings and hypotheses recur across two runs, and which come from one run only.

## Configuration

Identical to the [first Fable rebuild](rebuild-claude-fable-5-2/), except the sandbox:

| Item | Value |
|---|---|
| Brief | `brief.md` of the first rebuild, copied byte for byte (dated 2026-11-13) |
| Harness and model | Claude Code 2.1.318, `claude-fable-5-2`, effort `max` |
| Limits | No cost cap; 20 resumes; 24 h per run; a usage limit waits for the next window |
| Isolation | As in the [plan](rebuild-plan.md#isolation); the first rebuild's sandbox is outside the replicate's |
| Stage 2a | As in the [stage 2a plan](stage-2a-plan.md), chained after stage 1 |
| Sandbox | `rebuild-claude-fable-5-2-r2`, outside the repository |

It runs in parallel with the first Fable rebuild's stage 2a, on the same Claude usage window.

## Comparison

Stage 2b compares ours and the three rebuilds, shown as `rebuild-a`, `rebuild-b` and `rebuild-c` in an order the comparator does not know. After the comparison, an item of one Fable run with a counterpart in the other counts as recurring; the triage gives more weight to recurring items than to items of one run only.
