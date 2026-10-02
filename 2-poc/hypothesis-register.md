# Hypothesis register

Each component of [model v0](model-v0.md) rests on a hypothesis. A **crutch** component compensates for an assumed weakness of the model and can become unnecessary; an **environment** component gives the model the means to act or to check itself ([A6](../1-state-of-the-art/a6-durability.md)). A row is updated after each measurement; a component with no measured gain is removed.

| Component | Hypothesis | Nature | Experiment | Result |
|---|---|---|---|---|
| `assertions.yaml` + supersession rule | Without filtering by date and authority, the agent picks up outdated or low-authority information | Environment | E2 | Not measured (2026-09-23) |
| Role views (`project.py view`) | The role's view is enough, costs less than the raw documents and stays bounded as the project grows (`check` warns above 32,000 characters) | Environment | E1, E2 | Not measured |
| `log.md` | Reading the changes since one's last session is enough to know what the others are doing | Environment | E1 | Not measured |
| `questions.yaml` + human arbitration | The agent must not settle an authority conflict | Governance | E2 | Not measured |
| Skill `integrate-source` | Without a procedure, the agent does not distinguish the types of conflict | Crutch | E2, E5 | Not measured |
| Skill `start-session` | Without instructions, the agent reads too much or too little | Crutch | E5 | Not measured |
| Skill `hand-over` | Without instructions, the agent leaves no usable trace | Crutch | E1, E5 | Not measured |
| Skill `review-deliverable` | A fresh-context reviewer finds discrepancies that the author does not see | Crutch | E5 | Not measured; opposite instructions depending on the model |
| `project.py check` | Deterministic checks prevent structural errors | Environment | E5 | Not measured |
| `Covers:` + `project.py to-review` | Without an explicit link, deliverables that depend on superseded information are not reviewed | Environment | E2 | Not measured |
| Minimal `AGENTS.md` | Conventions that cannot be inferred must be written down; the rest hurts | Environment | E3, E5 | Not measured |
| Adapters: `.claude/skills` link, `CLAUDE.md` = `@AGENTS.md` | Without them, a tool does not load the entire base | Environment | E3 | Loading verified on 2026-09-24 ([capture](capture/README.md)): the link is required by Claude Code; `CLAUDE.md` is optional since v2.1.281. 2026-10-02: the same link serves a workstation-level `~/.agents/skills/`; Codex lists a skill twice if it is also in the project. Effect on tasks not measured |
| Routing: decision model for classifying | A lightweight classifier is enough for clear-cut cases | Economics | E4 | Not measured |
| Decision model at fixed points (task start, failed check, question to the user, permission) | At extreme confidence it decides as the human would; otherwise it hands over. After a failed check, choosing between a retry and the user beats retrying by default | Economics | E4 | Not measured |
| Pre-task skill selection and search (H8) | Curated, task-specific skills chosen before the task improve quality; generic ones do not | Environment | E8 | Not measured |
| Reader / actor separation | Breaks the trifecta at low efficiency cost | Security | E7 | Not measured |
