# Tools

Reviewed 2026-11-22. The tools below have a role in a proposed comparison. The [2026-09-23 inventory](notes/2026-09-23/tools-ecosystem.md) and its [2026-09-24 verification](notes/2026-09-24/check-a8-tools.md) preserve the broader survey, including project-management overlays, document converters and direct-API frameworks.

| Question | Options and what they would contribute |
|---|---|
| Can the same overlay run on different hosts? | Use Claude Code and Codex as the two references. The [portability comparison](rq3-portability.md) covers Hermes, OpenCode and DeepSeek Harness. The [model timeline](models.md) records the optional local Hermes configuration. |
| Does structured state pay for its maintenance? | Start with plain files. Graphiti offers dated graph state. Omnigraph offers typed state with branches and reviewable merges. Either is a candidate once the simple comparison justifies the extra component. [graphiti, omnigraph — C, maintainer documentation] · [Memory](rq1-memory.md) |
| Does learning a decision improve on a fixed rule? | DSPy provides a framework and GEPA a candidate optimizer for a development-set policy. Freeze and score the result on separate episodes. [khattab-2024-dspy, gepa — A] · [Judge](rq2-judge.md#optimize-the-policy-before-evaluation) |
| How could the same task be graded independently? | Harbor provides agent evaluation environments. Inspect provides tasks, solvers and scorers. Either could host selected checks after verifying that it preserves the ordinary harness entry point, tools and timing. [harbor, inspect — C, maintainer documentation] · [Evaluation](rq4-evaluation.md) |
| How can token costs be reconstructed? | Claude Code documents OpenTelemetry usage events. ccusage summarizes local CLI logs. Check which calls and cache fields a given source covers against the resolved run, and keep the owner's elapsed time and account charges separate. [claudecode-otel — C, vendor documentation] [ccusage — D, maintainer repository] |
