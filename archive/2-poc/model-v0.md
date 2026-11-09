# Model v0

Proposal to be tested by the POC, derived from the [state of the art](../1-state-of-the-art/README.md). Deliberately minimal. The ready-to-use files are in the [template](template/).

## Principles

| # | Principle | Basis |
|---|---|---|
| P1 | Isolate contexts, share artifacts. | [A1](../1-state-of-the-art/a1-coordination.md) |
| P2 | Split agents' work by context, not by role; only one writer per zone. | A1 |
| P3 | Filter before injecting: an agent sees only the information that is valid and useful for its task. | [A2](../1-state-of-the-art/a2-evolving-context.md) |
| P4 | Each piece of information has a validity date and an authority. | A2 |
| P5 | Separate the durable (knowledge, environment) from the perishable (instructions, adapters). | [A6](../1-state-of-the-art/a6-durability.md) |
| P6 | Minimal instructions, written or reviewed by humans and evaluated before adoption. | A2, [A5](../1-state-of-the-art/a5-model-adaptation.md) |
| P7 | Control through deterministic checks rather than instructions. | A1, A6 |
| P8 | The human validates at the boundaries: spec, plan, merge, arbitration. | A1, [A9](../1-state-of-the-art/a9-security.md) |
| P9 | The agent that reads untrusted content does not act; the one that acts does not read it. | A9 |
| P10 | Portability relies on standard files and scripts. | [A3](../1-state-of-the-art/a3-agnosticism.md) |

## Layer 1 — Project knowledge

A versioned `project/` folder, in the main repository or in a dedicated repository shared between roles.

| File | Contents | Who writes |
|---|---|---|
| `README.md` | Purpose, stakeholders, source hierarchy | PM |
| `roles.md` | Directory: holder, write scope, view it reads, who to consult for what | PM |
| `state.md` | State per role: in progress, blocked, done (with evidence) | Each role, in its section |
| `log.md` | Dated events, one line each, append-only | All |
| `assertions.yaml` | Facts, requirements, constraints | integrate-source skill |
| `questions.yaml` | Conflicts and open questions | integrate-source skill, all |
| `decisions/` | Arbitrations and ADRs | PM |
| `glossary.md` | Project language | All |
| `sources/` | Inputs converted to Markdown, dated, never modified | integrate-source skill |

`roles.md` serves as a "who knows what" directory (transactive memory). `log.md` lets each role read what has changed since its last session.

### Reading and growth

The files keep the whole history; agents never read them whole. They read views, which stay bounded as the project grows.

| File | Grows | What an agent reads | Bounded by |
|---|---|---|---|
| `state.md` | No: current items only | The whole file | Roles × current items |
| `log.md` | Yes, append-only; monthly archives `log-YYYY-MM.md` | `log --since` its last session | Activity since that session |
| `assertions.yaml` | Yes: superseded assertions stay | `view --role`, or `--topic`: active assertions only | Live facts of the role; `check` warns above 32,000 characters (about 8,000 tokens) |
| `questions.yaml` | Yes | Open questions, in the view | Open conflicts |
| `decisions/`, `sources/` | Yes, one file per item | One file, from an identifier cited in an assertion | One item |

The full history serves dated views (`view --date`), audit ("who decided, when") and targeted search by identifier or topic; git keeps every version. At J3, the scenario's largest role view is 2,562 characters for 47 assertions.

### Assertion

```yaml
- id: A-031
  statement: Payment accepts bank card (Stripe) and PayPal.
  topic: payment
  status: validated        # proposed | validated | contested | superseded | abandoned
  valid_from: 2026-10-02
  source: sources/2026-10-02-minutes-steering-committee-2.md#arbitrations-validated-by-the-client
  author: C. Roux (client, e-commerce director)
  authority: 2             # rank in the project hierarchy
  supersedes: [A-012]
  roles: [dev, qa]
```

- An assertion is never deleted: it moves to `superseded` or `abandoned`.
- `valid_from` dates the fact in the world. The git history gives the date on which the project recorded it.
- `roles` is used to build the role views.
- A deliverable that depends on an assertion cites its identifier ("Covers: A-031"). When the assertion is superseded, the script lists these deliverables as "to review". This is a minimal cascading invalidation.

### Source hierarchy

Declared in `project/README.md`. This is the default value; each client adjusts it depending on how they validate.

1. Contract, signed amendment
2. Arbitration validated by the client
3. Specification validated by the client
4. Minutes validated by the client
5. Email from a client decision-maker
6. Unvalidated minutes, email from a non-decision-maker
7. Oral, chat, raw transcript

**Supersession rule:** an assertion supersedes another only if it is more recent **and** of equal or higher authority (lower or equal rank).

| Case | Handling |
|---|---|
| More recent, lower authority | Open question |
| Older (late import) | Ignored, with a trace in the log |
| Probable error (transcription, aberrant figure) | Flagged, without creating an assertion |

## Layer 2 — Protocols

Short procedures, as skills in the standard format, loaded on demand ([`template/.agents/skills/`](template/.agents/skills/)).

| Skill | Trigger | Steps |
|---|---|---|
| `integrate-source` | New source (meeting, email, document) | 1. Convert to Markdown in `sources/`, with date, type, author and validation. 2. Extract the candidate assertions, read-only. 3. Classify each candidate against the active assertions on the same topic: new, duplicate, confirmation, supersession, conflict, probable error. 4. Apply the supersession rule; open a question in case of conflict. 5. List the deliverables to review. 6. Write a line to the log. |
| `arbitrate` | Open question | The human decides. The decision becomes an assertion of authority 2 (and an ADR if it is structural). The question is closed and the log updated. |
| `start-session` | Start of a role's session | Read its entry in `roles.md`, `state.md`, the log since the last session and the view for its role. The rest is read on demand. |
| `hand-over` | End of a task | Update its section of `state.md`, with the evidence. Write a line to the log: what is done, the decisions, the impact on the other roles, the open points. |
| `review-deliverable` | Before human validation | A fresh-context reviewer, read-only, compares the deliverable with the active assertions and returns its discrepancies to the owner role. |

Two protocols are not skills: the project **setup** (choose the project-type pack, import the history by dating it to the event, write an `AGENTS.md` reduced to non-standard conventions) and the **harness review** (with each new model, replay the ablation protocol and maintain the [hypothesis register](hypothesis-register.md)).

Deterministic checks are handled by [`project.py`](template/tools/project.py) rather than by instructions: assertion schema, supersession rule, valid references, deliverables to review.

## Layer 3 — Adapters

Thin and disposable: each one is justified by a measurement.

| Element | Base | Claude Code | Codex | OpenCode | Direct API |
|---|---|---|---|---|---|
| Rules | `AGENTS.md` | `CLAUDE.md` = `@AGENTS.md` in each folder that has an `AGENTS.md` | Native, from the root to the launch folder | Native | Injected into the system prompt |
| Protocols | `.agents/skills/`; skills shared across projects in `~/.agents/skills/` | `.claude/skills` link → `../.agents/skills`, which works without being documented; same at user level ([capture](capture/README.md)) | Native | Native (also reads `.claude/skills/`) | Loaded by the client application |
| Views, checks | `tools/project.py` | Shell | Shell | Shell | Direct call |
| Model and effort | Table below | Settings, subagents | `.codex/config.toml` (trusted project), `.codex/agents/*.toml` | Per-agent configuration | API parameters |
| Decision points (H4) | A decision service exposed as an MCP tool ([A5](../1-state-of-the-art/a5-model-adaptation.md)); after a failed check, the launcher calls it between sessions | `mcp_tool` hooks: UserPromptSubmit (task start), PreToolUse on AskUserQuestion (answer), PermissionRequest | `mcp_tool` hooks: UserPromptSubmit, PermissionRequest; the agent's questions cannot be answered by a hook | Plugin: `chat.message`; `permission.asked` and `question.asked` answered through the HTTP API | In the client's loop |
| Security | Container, egress proxy, central policy | Managed settings; sandbox to enable (disabled by default) | `requirements.toml`, sandbox | Permissions; container required (no sandbox) | Gateway |

### Initial routing

Values to measure, not recommendations.

| Task | Model | Effort | Reason |
|---|---|---|---|
| Classify a candidate assertion | Decision model (Jev or local alternative) or small model, then escalation above an uncertainty threshold | — | Typed decision, high volume |
| Start of a task: initial effort, skills to load, search for existing skills first (H8) | Decision model at the task-start hook; escalation if unsure | — | Typed decision, every task |
| Question to the user, permission request | Decision model at the matching hook, only at extreme confidence; otherwise the human | — | Fewer interruptions without settling conflicts |
| Extract the assertions from a source | Intermediate model | Low to medium | Reading, little reasoning |
| Role tasks: plan, tests, state | Standard model | Default; after a failed check, the decision model chooses: retry at higher effort, or stop and report to the user | — |
| Review | Another model family if possible | Medium | Diversity of errors |
| Arbitration | Human | — | Responsibility |

## Out of scope for v0

No in-house orchestrator, vector database or knowledge graph. These are options to evaluate after the measurements on the minimal version.
