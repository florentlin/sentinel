# Glossary

| Term | Definition |
|---|---|
| Agent | LLM that acts in a loop with tools (read, write, execute) toward a goal. |
| Harness | Software layer that turns a model into an agent: loop, tools, system prompt, context management. E.g., Claude Code, Codex, OpenCode. |
| Overlay | Workflows, roles and prompts added on top of a harness. E.g., OmO, BMAD, Spec Kit. |
| Crutch | Component that compensates for an assumed weakness of the model: behavior instruction, mandated planning or verification, persona. Perishable. |
| Environment | Component that gives the model the means to act and to check itself: tools, tests, sandbox, state, project knowledge. Durable. |
| Role | Responsibility in the project (project manager, dev, QA…), held by a human assisted by agents. Distinct from the splitting of agents, which is done by context. |
| Context | What the model sees at a given moment: instructions, history, tool results, files. Bounded by the context window. |
| Context engineering | Choice of what goes into the context: selection, compression, isolation. |
| Context rot | Performance degradation when the context grows longer or fills with noise. |
| Compaction | Summary of the context to extend a session. |
| Prompt cache | Reuse of an identical context prefix from one request to the next, billed about 10 times cheaper. |
| Subagent | Agent launched by another, with its own context; returns a condensed result. |
| Orchestrator | Agent or program that splits, delegates and assembles. |
| Reasoning effort | Thinking budget allocated to the model; parameter specific to each provider. |
| Routing | Choice of model or effort according to the task. |
| Decision model | Model that returns typed values and probabilities rather than text. E.g., Jev. |
| Skill | Folder of instructions and resources loaded by the agent on demand (Agent Skills standard). |
| MCP | Model Context Protocol: standard for connecting agents to tools and data. |
| AGENTS.md | Instruction file for coding agents, read natively by most tools. |
| Assertion | Dated, sourced fact, requirement or constraint, which a more recent assertion of at least equal authority can supersede. |
| Authority | Rank of a source in the hierarchy declared by the project (contract, validated spec, minutes…). |
| Role view | Extract of the project state limited to what a role needs. |
| ADR | Architecture Decision Record: record of a decision, its context and its consequences. |
| Ablation | Removal of a component to measure its contribution. |
| pass@k, pass^k | Success in at least one of k trials; success on each of the k trials (stability). |
| Evidence level | Reliability of a source, from A to D (see [methodology](methodology.md)). |
