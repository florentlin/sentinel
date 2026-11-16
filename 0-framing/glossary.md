# Glossary

Updated: 2026-11-16 · Version: 2.1 ([decision 0008](../decisions/0008-reframing.md), [decision 0009](../decisions/0009-critique-triage.md))

The glossary holds only terms that the [problem statement](problem-statement.md) and the [methodology](methodology.md) use.

| Term | Definition |
|---|---|
| Model | The LLM, and only the LLM. |
| Agent | A model acting in a loop with tools toward a goal. |
| Harness | The program that runs the agent loop: it calls the model, executes tools and manages the context. A vendor's harness comes from a model vendor and runs that vendor's models (Claude Code, Codex, DeepSeek Harness); a vendor-neutral harness runs any model through its API (OpenCode, Hermes). The ChatGPT and Claude apps are harnesses too. |
| Extension point | A place where a harness accepts additions: files it reads, settings, hooks, MCP servers, skills. |
| Bare harness | A harness on its default settings, with no overlay at any level. |
| Overlay | Everything added to a harness without changing its code: instructions (`AGENTS.md`, `CLAUDE.md`), skills, tools (scripts, MCP servers), hooks, subagents, settings, wrappers. It applies at the user, team, project or folder level. |
| Configuration | A harness, an overlay (possibly empty) and the models it may call. The unit compared in experiments. |
| Orchestrator | Overlay component that splits a task into subtasks, has each run in a harness session, and assembles the results. When it mixes vendors, it runs outside the harnesses. |
| Judge | Overlay component that makes a typed decision at a fixed point of a session: routing, skills to load, retry or stop after a failed check, approve or escalate a permission request. It runs on a model or a classifier. |
| Routing | The judge's choice of model and reasoning effort for a task or a subtask. |
| Memory | Knowledge that persists between sessions and is loaded back into the context. The harness keeps native memory; the overlay keeps overlay memory. |
| Skill | A folder with a `SKILL.md` file and resources, loaded by the agent when relevant (Agent Skills specification). |
| Hook | A script the harness runs at a fixed event of a session: session start, prompt submitted, permission request. |
| Subagent | An agent launched by another, with its own context, that returns a condensed result. |
| MCP | Model Context Protocol: a protocol that connects agents to tools and data. |
| Wrapper | Code outside the harness that runs before, around or after a session. |
| Project | A series of tasks toward one goal, spread over many sessions, drawing on shared knowledge: documents, decisions, conventions. |
| Session | Work of a harness from a start without an earlier transcript. Resuming the transcript or compacting the context continues the session; a sub-agent belongs to the session that launched it. |
| Episode | A segment of a project replayed as one unit of comparison: its tasks share artifacts and memory, so they are not independent. |
| Task | A unit of work with an expected result, given to an agent. |
| Role | A responsibility in a project, held by a human or an agent. Job titles (project manager, developer, QA) are reference points, not a closed list. |
| Context | What the model sees at a given moment: instructions, history, tool results, files. |
| Reasoning effort | A discrete level set per request; each provider sets its own values and default. |
| Prompt cache | Reuse of an identical context prefix from one request to the next; cache reads are billed below the normal input price. |
| Testbed | The tasks and sources that produce the evidence. |
| Scripted user | A model or script that answers the agent's questions from a hidden answer sheet, in place of the user. |
| Grader | A model or script that scores outputs during an evaluation. |
| Lift | The difference between two named configurations on one result (success, tokens, time, interventions, human minutes), on the same episodes. |
| Cost–quality plane | A plot where each configuration is a point; a configuration is worth keeping only if no other gives better quality at equal or lower cost. |
| Evidence level | Reliability of a source, from A to D ([methodology](methodology.md#sources-and-evidence-level)). |
