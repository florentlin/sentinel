# RQ2 (core): What happens when project information changes or contradicts itself, and what helps?

Status on 2026-11-13: the failure pattern is supported by several independent A and B sources; each fix rests on a single study [wilie2024beliefr, stale2026, halumem2025, xu2026precedence].

A † marks a figure taken from a part of a paper that the reading tool summarised instead of quoting, for example the update rates of [halumem2025]; re-check it against the PDF before reuse.

## Short answer

- By default, models and memory systems handle changed information badly: updates are mostly missed, and a model that can state the new fact often still acts on the old one [halumem2025, stale2026, wilie2024beliefr].
- Coding agents often follow an outdated instruction file, from none to nearly all runs depending on the kind of instruction, and they do so even when they notice the conflict [xu2026precedence, staleinstr2026].
- Accuracy falls to about 40% when instructions from many levels of authority conflict [manyih2026].
- Measured fixes: deciding at write time whether a stored item is kept, stale or replaced; one explicit precedence sentence; an explicit step that names the type of conflict; giving requirements in one consolidated message [stale2026, xu2026precedence, cattan2025dragged, laban2025lost].

## Findings

### Types of conflict and default behaviour

- F2.1 A survey (EMNLP 2024, first posted 2024-03-13) separates three conflicts: between the context and what the model learned in training, between pieces of context, and inside the model's own knowledge; "No definitive rule exists for whether a model prioritizes contextual or parametric knowledge"; inconsistencies "exert a minimal effect on the confidence levels of models" [xu2024conflicts].
- F2.2 Disagreeing sources (2025-06-10; 458 search queries labelled by experts): no conflict 161, complementary information 115, conflicting opinions 115, outdated information 62, misinformation 5; each type calls for a different response, and for outdated sources the expected one is to "prioritize the up-to-date information"; "LLMs often struggle to appropriately resolve conflicts between sources"; †models name the right conflict type in 53.9% to 65.3% of cases [cattan2025dragged].
- F2.3 Belief revision (EMNLP 2024, first posted 2024-06-28; about 30 models): "LMs generally struggle to appropriately revise their beliefs in response to new information"; there is a trade-off, since "models adept at updating often underperformed in scenarios without necessary updates"; †GPT-4 Turbo kept a belief correctly in 86.72% of cases and updated it correctly in 16.76%; †prompting methods added about 1 point [wilie2024beliefr].
- F2.4 Information that arrives in pieces (ICLR 2026, first posted 2025-05-09; over 200,000 simulated conversations): the same task given over several turns instead of at once lowers performance by 39% on average; models "make incorrect assumptions about underspecified details" and "rely too heavily on previous (incorrect) answer attempts"; †the loss is mostly unreliability (+112%) and less a lower best case (-16%); †a final recap of all information recovers part of it (one model: 86.8 at once, 50.4 in pieces, 66.5 with recap) [laban2025lost].

### Memory under updates

- F2.5 Updating is a named ability in memory benchmarks: LongMemEval (ICLR 2025, first posted 2024-10-14) tests "knowledge updates" as one of five abilities, and reading the full history costs 30% to 55% of accuracy against reading only the relevant sessions [wu2024longmemeval].
- F2.6 Dropping a superseded fact (MemoryAgentBench, version 4 of 2026-06-28): †no method exceeds 28% on multi-step questions that depend on a replaced fact; GPT-4o reaches 60.0% on single-step and 5.0% on multi-step questions [hu2025memoryagentbench].
- F2.7 Updates are mostly missed, not garbled (HaluMem, 2025-11-05; six memory systems): †share of required updates carried out correctly on the medium set: 62.11% (MemOS), 25.50% (Mem0), 5.20% (Memobase); on the set of about one million tokens Mem0 carries out 1.45% and omits 98.51%; wrong updates stay under 1% [halumem2025].
- F2.8 Knowing is not using (STALE, 2026-05-07; 400 scenarios in which a later statement silently invalidates an earlier one, 1,200 questions): the best model reaches "only 55.2% overall accuracy"; Gemini 3.1 Pro states the valid fact in 92.0% of one scenario type, adapts its behaviour in 71.0% and rejects a question built on the outdated premise in 30.0%; "Models often accept outdated assumptions" [stale2026].
- F2.9 Retrieval does not close the gap: †one memory framework retrieved the new evidence in 77.5% of cases and still failed in 56.1% to 99.0% of those, depending on the question type [stale2026].
- F2.10 Fix measured in the same paper: †labelling each stored item KEEP, STALE, REPLACE or UNKNOWN when new information arrives, then searching for items that depend on it, raised a small model from 8.7% to 68.0% at about 0.37 USD per scenario against 0.02 USD for a light memory; the authors call it a prototype and test single changes only [stale2026].
- F2.11 Validity intervals (vendor claim, Zep, 2025-01-20): every stored fact carries the dates between which it is valid and the dates at which the system learned and retired it; a contradicting fact closes the old one instead of deleting it; reported LongMemEval accuracy 71.2% against 60.2% for the full history [rasmussen2025zep].
- F2.12 Update operations in a product (vendor claim, Mem0, 2025-04-28): a model chooses ADD, UPDATE, DELETE or NOOP against the ten most similar stored memories; the graph variant marks conflicting relations invalid instead of removing them [chhikara2025mem0].
- F2.13 Governing stored state is the thin part of the literature (survey of 2026-06-29): six properties to track for any stored item (authority, scope, mutability, provenance, recoverability, actionability); †of 435 works, 66 address forgetting and 27 rollback [ding2026alwayson].
- F2.14 Where a new instruction is written matters (vendor claim, documentation read on 2026-11-13): †the project instruction file is read again after compaction, while instructions given only in conversation are lost [claudecode2026memory].

### Instructions and rules that go stale or collide

- F2.15 Outdated instruction file against working code (2026-10-22; 320 runs on 40 Python projects with two coding agents): "Without the sentence, 90.1% of the agents' choices followed the stale file"; "Claude Code pointed out the conflict in 79 of 80 runs and still followed the file"; the other agent named the conflict in 2 of 80 runs and rewrote existing code to match the file in 20 of 80 runs, 17 of which then failed the project's tests; the authors attribute the behaviour to the file reaching the model as an instruction while the code reaches it as tool output [xu2026precedence].
- F2.16 Fix in the same study: one sentence in the user-level instruction file ("When a repository's documentation and its existing code disagree, follow the conventions used in the existing code…") raised the share of choices that follow the code from 4.2% to 91.4% and the test pass rate from 89.4% to 100% [xu2026precedence].
- F2.17 Outdated instructions in ordinary tasks (2026-11-06; 732 runs of one coding agent on 22 tasks): an outdated test command was used in 78 of 80 runs and †ran no tests at all in 64 of them; an outdated code location was used in 0 of 84 runs; the cost was about two extra tool calls per run and †task success did not change; †the agent mentioned the mismatch in 21 of 133 encounters and edited the instruction file in 0 of 732 runs; "Correcting the instructions eliminated operations on obsolete paths, while removing them prevented most." [staleinstr2026].
- F2.18 Drift in a real rule set (2026-10-23; one author's repository followed for six weeks): "Stale documentation (drift) was the largest failure class (48 of 118)"; the rule text grew from 4,921 to 17,366 words at its peak; one audit pass by a model found about half of 47 known stale statements and "at least 93 % of its findings were correct"; when four past failures were replayed, "In three of those four, the failure did not happen, with or without its fix"; the author calls the results exploratory [lessons2026].
- F2.19 Many levels of authority (EMNLP 2026 Findings, first posted 2026-04-10; 853 tasks with up to 12 privilege levels): frontier models "perform poorly (~40% accuracy) when instruction conflict scales"; "performance consistently degrades as IH tiers increase"; †more reasoning effort helps (one model: 15.5% with none, 60.9% with high); the authors point to tiered instruction files of coding agents as an everyday case [manyih2026].
- F2.20 Instruction files are live documents (2025-11-17; 2,303 files): †59% to 67% of them are modified in more than one commit, and they "evolve like configuration code through frequent, small additions" [chatlatanagulchai2025readmes].
- F2.21 A specification as the single reference (practitioner report, 2025-10-15): in spec-driven tools "The spec becomes the source of truth for the human and the AI", yet "I frequently saw the agent ultimately not follow all the instructions", and long generated specifications were heavy to review [bockeler2025sdd].
- F2.22 Naming the conflict helps in search settings (2025-06-10): †telling the model the true conflict type improved the appropriateness of answers by 24 points on average, and a two-step pipeline (classify the conflict, then answer) by 9 points; explicit conflict reasoning "significantly improves the quality and appropriateness of their responses" [cattan2025dragged].

## Contradictions (both versions kept, dated)

- C2.1 Do agents report an outdated instruction? One agent did in 79 of 80 runs and another in 2 of 80 (2026-10-22); †one agent did in 21 of 133 encounters (2026-11-06); the first study builds conflicts between a file and existing code, the second uses outdated commands and paths [xu2026precedence, staleinstr2026].
- C2.2 How often is the outdated instruction followed? In 90.1% of choices (2026-10-22) against a range from 78 of 80 runs for a command to 0 of 84 for a code location (2026-11-06) [xu2026precedence, staleinstr2026].
- C2.3 Does a prompt-level fix work? One sentence moved choices from 4.2% to 91.4% (2026-10-22) and †naming the conflict type added 9 to 24 points (2025-06-10); against that, †prompting methods added about 1 point for belief revision (2024-06-28) and †a recap recovered only part of the multi-turn loss (2025-05-09) [xu2026precedence, cattan2025dragged, wilie2024beliefr, laban2025lost].
- C2.4 Update handling in Mem0: described as built in (vendor claim, 2025-04-28) against †74.02% of required updates omitted in an independent test (2025-11-05) [chhikara2025mem0, halumem2025].
- C2.5 Keep failed attempts in the context? Yes, "leave the wrong turns in the context" (vendor claim, Manus, 2025-07-18); against that, models "rely too heavily on previous (incorrect) answer attempts" (2025-05-09) and accuracy at later turns falls as more of the model's own errors sit in the context (ICLR 2026, first posted 2025-09-11) [manus2025context, laban2025lost, sinha2025illusion].

## Gaps

- No benchmark was found for contradictions between project documents written by several people over several sessions; the closest ones use one user and one change, or web search results [stale2026, hu2025memoryagentbench, cattan2025dragged].
- Repeated changes and gradual drift are untested: the scenarios hold a single change of state [stale2026].
- LoCoMo, the benchmark most used by memory vendors, has no knowledge-update questions according to a vendor claim of 2025-05-06 [zep2025mem0reply].
- Whether an agent should settle a conflict itself or hand it to a person is not measured; which past interactions an agent should take into account is listed as an open communication challenge (2024-11-28) [bansal2024challenges].
