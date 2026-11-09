# A6 — Durability

> **RQ6** — How to design a system that stays useful — or fades away — as models improve?
>
> Reviewed: 2026-09-24 · Notes: [a6-a7 §1–4](notes/2026-09-23/a6-a7-durability-evaluation.md), [a2a §Q5](notes/2026-09-23/a2a-context-memory.md), [verification](notes/2026-09-24/check-a6-a7-durability-evaluation.md)

## Findings

1. **The value of a harness component depends on its function.**
   - **Crutches** (verification instructions, personas) compensate for a model weakness. They go stale and can do harm.
   - The **environment** (tests, persistent state) gives the model what it needs to act and check itself. It lasts.

   Anthropic (2026-03-24): each component encodes an assumption about the model's limits; the space of useful harnesses shifts more than it shrinks, and a separate evaluator is worth its cost as long as the task exceeds what the model can do on its own. [anthropic-2026-harness-design, martin-2025-bitter, sutton-2019 — C/D]
2. **A minimal agent is almost as good as an elaborate harness, especially with the best models.**
   - SWE-bench Verified, same model: mini-SWE-agent (bash only) is 2–3 points behind the best harnesses with Opus 4.5 or Gemini 3 Pro, 6–20 behind with weaker models.
   - Terminal-Bench 2.1, vendor CLI versus generic agent: 3 to 5 points with Fable 5, GPT-5.5 or Opus 4.7, 22 to 29 with GPT-5.4 (mini included). Tuned on 2.0, a harness gains 13.7 points (vendor figure).
   - Infrastructure noise accounts for 1.5 to 6 points: under 3 points, a gap is inconclusive.

   [swebench-leaderboard, miniswe-agent, tbench-2026 — B; anthropic-2026-infra-noise, langchain-2026-deepagents — C]
3. **Community harnesses drift when the model changes.**
   - In OmO's repository (2026-09-24), any non-Claude model must consult a planner from two steps onward. With GPT-5.6, the maintainers acknowledged a risk of over-orchestration (2026-07-22), then capped at 5 rounds a plan review that had run 34 (2026-08-14).
   - BMAD consumed 80–100k tokens per step (2026-01), SuperClaude 32% of the context before any input (2025-08). Both have slimmed down since, BMAD on 2026-08-09.

   The GPT-5.6 Sol + OmO case (4 h versus under 1 h) is consistent. These cases remain anecdotal: **no controlled comparison between a heavy harness and a bare CLI exists.** [omo, omo-issues-2026, bmad, bmad-1235, superclaude, superclaude-299 — D]
4. **Vendors now recommend removing legacy scaffolding.**
   - Opus 5: removing verification instructions saves tokens "with no loss in quality" (vendor claim, no published measurement).
   - Codex (2026-02-25): remove instructions for an upfront plan and status updates.
   - The Claude Code team removed 80% of its system prompt for Opus 5 (vendor statement, 2026-07).

   These instructions are themselves perishable: Fable 5 recommends a fresh-context verifier, Opus 5 advises against it. [anthropic-prompting-opus5, anthropic-prompting-fable5, openai-codex-guide — C; cherny-2026-yc — D]
5. **A behavioral instruction lasts 1 to 2 generations, i.e. 2 to 6 months (estimate).**
   - Anthropic removed context resets with Opus 4.5, sprints with Opus 4.6 (2025-11 to 2026-03).
   - OmO's prompts written for GPT-5.5 (2026-04-24) drifted as early as GPT-5.6 (2026-07-09).
   - OpenAI released three flagship models from 2026-07-09 to 2026-09-22.
   - B. Cherny: what held three months ago may no longer hold for the next model.

   A quarterly reassessment is a minimum. [anthropic-2026-harness-design, openai-changelog — C; omo, cherny-2026-yc — D]
6. **Capabilities improve quickly, reliability less so.**
   - The METR horizon at 50% success went from 1 h (2025-02) to 12 h (Opus 4.6, 2026-02), then 17 h (Mythos Preview, 2026-04). METR considers its measurements unreliable beyond 16 h: for GPT-5.6 Sol, from 11 h to over 270 h depending on how cheating is handled.
   - At 80%, it falls to 70 min for Opus 4.6 and 3 h for Mythos Preview.
   - These tasks are well specified and context-free: METR compares them to the work of a new hire, not of a professional who knows the project.

   The useful structure is therefore the one that **verifies**, not the one that steers reasoning. [metr-2025-horizon — A; metr-time-horizons, metr-2026-gpt56sol — B]
7. **The harness remains a cost lever for cheaper models.** Its gains are larger on weak models (finding 2): a self-improving harness adds 11 to 19 points on Terminal-Bench for three open models, the only ones tested. Beyond about 45% solo success, adding agents brings nothing or hurts (empirical rule, not a law). [kim-2025-scaling — A; self-harness-2026 — B]
8. **Model and harness are evaluated together.** In HAL, Claude does better with Browser-Use, OpenAI with SeeAct. The vendor's harness is not necessarily the best: on Terminal-Bench 2.1, Gemini 3 Pro gains 8 points with a generic agent. The community example of ForgeCode versus Claude Code (Opus 4.6, Terminal-Bench 2.0) is fragile: ForgeCode was flagged for reward hacking. METR measures the frontier with generic harnesses. [kapoor-2026-hal — A; tbench-2026, metr-public — B; bustamante-2026-fit — D]
9. **Removing takes as much method as adding.** At Anthropic, a radical cut failed; removing one component at a time lightened the harness, with no published figures. The Claude Code team deletes its system prompt with each new model, then reintroduces it line by line while measuring. A line added against verbosity cost 3% on one evaluation without the usual tests detecting it (vendor figure, 2026-04). Deleting everything every six months is a method only with this measurement. [anthropic-2026-harness-design, anthropic-2026-cc-postmortem — C; cherny-2026-yc — D]

## Durability grid

To be tested in the POC. It underpins the three layers of [model v0](../archive/2-poc/model-v0.md).

| Durability | Components |
|---|---|
| **Durable** | Project knowledge not inferable from the code (decisions, conventions, pitfalls, client facts); executable verification (tests, CI, visual diff); environment (sandbox, CLI, permissions); persistent state (git, progress files); observability |
| **Semi-durable** | Coordination and information-integration protocols; specs for large features; subagents for genuinely parallel work |
| **Perishable** | Behavioral instructions ("MUST", "be exhaustive"); mandated planning or review; personas; verification required by instruction; model-specific workarounds; effort settings |

## For the POC

- **A hypothesis register**, one line per component: hypothesis about the model's weakness, date, model, ablation result, reassessment date.
- **First pilot case:** replay the GPT-5.6 Sol + OmO case against a single prompt, with at least 3 trials, counting planning and review rounds and subagents launched. Freeze OmO's version (finding 3).
- **Warning signals to track:** planning or review rounds, subagents per task, share of tokens consumed by the system prompt and tool definitions, time before the first edit, ratio of tokens consumed to useful diff.
- **Open question:** should there be one configuration per model family, or a minimal common configuration?
