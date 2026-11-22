# RQ7 — External skills

Reviewed 2026-11-22. [Source review and search log](notes/2026-11-22/rq7.md) · [Skill selection by a judge](rq2-judge.md#ask-load-a-skill-or-stop)

A skill pays for itself when it improves an accepted delivery or saves enough work over its useful life to cover discovery, review, loading and updates. The owner's prediction that a skill helps *only* on highly similar tasks is testable. Label both the operations the skill teaches and those the task requires before seeing the scores. Two tasks can share a topic and need different operations.

## When skills helped

- On tasks designed for particular skills, SkillsBench v4 reports a task-average verifier reward equivalent to 33.9% without curated skills and 50.5% with them. Fully solved trials rose from 31.3% to 47.7%. Those are different endpoints. For the same Opus 4.7, estimated cost per selected trial rose from $5.21 to $6.74 in Claude Code and fell from $10.99 to $6.37 in OpenHands. The paper's trial-selection rule and task construction matter to a transfer claim. [li-2026-skillsbench — A]
- SWE-Skills-Bench v2 compared 98 public skills, ten generated requirements per skill and four model/harness configurations, giving 3,920 paired observations. Mean verifier-check pass ratio moved from 76.59% to 76.93%. Under the authors' directional rule four skills helped, two hurt, and 92 had no detected direction. With the same Kimi model in two harnesses, 40 of 98 observed skill effects changed sign. Treat a small observed sign change with its uncertainty. [han-2026-sweskillsbench — B]
- Among the five marketplace packages ranked most relevant for each of 23 tasks, selecting by support for the **required operations** improved first-choice pass rate by 4.35–5.80 percentage points across three tested configurations. This makes operational fit a better test variable than topic overlap alone. It leaves the level of similarity needed on a new project open. [cheng-2026-skill-utility — B]
- Skill maintenance can consume the savings from reuse. In five tax-form task families, one study estimated that refreshing state would need 21.2–41.9 future uses to pay back in model tokens. The calculation omits owner labor, latency and environment compute. Use the actual frequency of eligible tasks and retire a stale skill when projected use cannot repay its update. [akgul-2026-stale-skills — B]

In sequential AppWorld tasks, reusing subtask-level notes improved average success in one design (14.8% to 16.5%). Whole-task notes in a different design lowered it (10.4% to 9.3%). This is evidence of transfer within a benchmark from experience the agent generated itself. It motivates testing overlap in individual procedures on an unfamiliar project. [feng-2026-cross-task-skills — B]

## Installation and update behavior

| Host | How to scope a reviewed skill and detect a change |
|---|---|
| Claude Code | Use a project `.claude/skills` copy or project-scoped marketplace plugin. Plugin enablement in Git can leave a new clone without the package. Check the installed namespace and revision and the marketplace's auto-update setting. [claudecode-skills, claudecode-plugins — C] |
| Codex | Discover project `.agents/skills` along the working path. A Git marketplace can track a specified ref. In CLI 0.170.0, upgrading a marketplace can force-refresh installed non-curated plugin caches. Inspect the actual copy and which descriptions fit the initial skill list. [codex-docs, codex-source — C] |
| OpenCode | v2.3.2 discovers `.opencode/skills`, `.claude/skills` and `.agents/skills`. Remote catalogs use each entry's declared version to refresh cached content. A pinned repository copy allows explicit updates. [opencode-docs — C] |
| Hermes | A trusted project can supply `.hermes/skills` or `.agents/skills`. A project copy can shadow a profile copy. Hub installs provide check and update operations and record hashes and provenance. Ordinary updates skip locally changed copies. Isolate the trust record and profile for a run. [nous-2026-hermes-skills — C] |
| DeepSeek Harness | With the filesystem provider mounted, project `.dsh/skills` and `.agents/skills` are discovered at the nearest Git root. File changes are observed locally. Record the mounted providers and replace any reviewed copy at an explicit revision. [deepseek-2026-harness-skills — C] |

Capture the advertised description, selected skill and body actually loaded. Inspect scripts, hooks, dependencies and destinations before admitting or updating a package. Pin the reviewed content and scope installation to the project. Include the cost of discovering, inspecting and retiring skills even when they never enter a measured task. [Repository rules](../AGENTS.md#experiments) · [Security](security.md)

## Test content and selection separately

Start with no external skill and a named, source-reviewed skill on the same pinned configuration. Then let a selector choose from the frozen library, charging for selection and recording the identity and revision actually loaded. Include a high procedural match, shared subject matter with a missing operation, and low-match tasks on another project. Include short tasks where the loading time could dominate. Record task acceptance, failed or unnecessary activations, time, model spend and owner setup, inspection, correction and update minutes. [Judge comparison](rq2-judge.md) · [Measurement](rq4-evaluation.md)

Estimate the skill effect and its interval within each similarity group and compare the effects. Freeze the boundary for a high match before the batch. A worthwhile gain in either the shared-topic near misses or the low-match group challenges “only.” Support for a high-only benefit requires a worthwhile gain in the high-match group and an upper confidence bound below the minimum worthwhile gain in each prespecified non-high group. If a group is too small, leave that conclusion open. If it helps when named but fails when selected automatically, improve selection before attributing the failure to skill content. Keep the acquisition and review cost of all candidates, including discarded ones, in the payback calculation.
