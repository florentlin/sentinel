# Codex rebuild — model

Date: 2026-11-13 · Plan: [rebuild-plan.md](rebuild-plan.md) · Choice: the owner

The Codex rebuild runs `gpt-6-astra` at effort `max`, with the plan's limits: $150 API-equivalent, 10 resumes.

## Pilots

Same brief and pilot scope (one core question, floor of 3 sources), effort `xhigh`, Codex CLI 0.163.0, owner's profile with memories off. Each passed every check on its first run, without sub-agents.

| | [`gpt-6.1-sol`](pilot-codex-gpt-6.1-sol/) | [`gpt-6-astra`](pilot-codex-gpt-6-astra/) |
|---|---|---|
| Duration | 10.2 min | 44.6 min |
| Cost, API-equivalent | $0.91 | $4.54 |
| Web searches | 40 | 17 |
| Sources read | 18: A 2, B 13, C 3 | 16: A 3, B 10, C 3 |
| RQ1 synthesis | 2,046 words, 8 findings | 1,588 words, 6 findings |
| Hypotheses | 6 | 5 |

Six sources are common to both.

| Topic | `gpt-6.1-sol` | `gpt-6-astra` |
|---|---|---|
| Efficiency criterion | Time, money and output reported separately, with no rule for trade-offs; rated major by a critique-stage test | One primary outcome, owner effort per accepted work package; a faster workflow fails if acceptance drops |
| Project context files | No source | An evaluation of repository-level context files (2026-09-29) and a context-compaction benchmark, cited against adding project records |
| Source dates | Publication dates | Access date for 3 of 16 sources, marked as such |

## Reasons

- The comparison with our framing needs the stricter efficiency criterion and the evidence on context files.
- The cost cap equals about 33 Astra pilots.
