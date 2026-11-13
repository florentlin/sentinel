# State of the art on 2026-11-13: working efficiently with AI agents on projects

## How to read

- Identifiers such as F1.12 (finding) and C2.1 (contradiction) point to the six syntheses of this folder, `RQ1.md` to `RQ6.md`; for example F1.12 is the independent comparison of memory methods in [hu2025memoryagentbench].
- Evidence levels: A peer-reviewed, B preprint or independent research, C vendor, D community or press; for example the meta-analysis [vaccaro2024combinations] is level A, and the post [anthropic2025harness] is level C and therefore marked as a vendor claim.
- A † marks a figure taken from a part of a paper that the reading tool summarised instead of quoting, as for the scores of [hu2025memoryagentbench] and [halumem2025]; re-check it against the PDF before reuse.
- Results age quickly: one research group measured a 19% slowdown with the tools of early 2025 (2025-07-10) and could no longer measure the effect reliably with the tools of late 2025 (2026-02-24) [becker2025rct, metr2026uplift].

## Answer to each question in one line

- RQ1 (core), contested: independent tests do not show specialised memory products beating simple baselines, which leaves plain project files reloaded at the start of each session as the cheapest candidate, still to be tested (F1.12, F1.13, F1.7) [hu2025memoryagentbench, vibemembench2026, he2026memoryarena].
- RQ2 (core), failure supported, fixes resting on single studies: changes are missed or ignored by default; an explicit precedence rule and arbitration at write time are the measured fixes (F2.7, F2.8, F2.10, F2.16) [halumem2025, stale2026, xu2026precedence].
- RQ3 (core), partly supported: structure decides whether more people or agents help; one writer with parallel readers is the recurring pattern (F3.4, F3.17) [synergy2026, kim2025scaling].
- RQ4 (core), contested: measured effects run from 19% slower to 50% more output, and beliefs exceed measurements (F4.1, F4.8) [becker2025rct, ju2025collaborating].
- RQ5 (secondary): the task length agents handle grows fast, but work that passes tests is often not acceptable and errors compound over long runs (F5.2, F5.4, F5.9) [metr2026th11, metr2026mergeable, slopcodebench2026].
- RQ6 (secondary): each project property has a benchmark, none covers them together, and automated scores run above human acceptance (F6.7, F6.12) [mazeika2025rli, metr2026mergeable].

## Cross-cutting findings

- X1 Project state has to live outside the conversation, in artefacts a person can read and correct: reading a full history costs 30% to 55% of accuracy, and simple baselines match or beat memory products in independent tests (F1.2, F1.12, F1.13) [wu2024longmemeval, hu2025memoryagentbench, vibemembench2026].
- X2 More context is not better context: irrelevant memory lowers success, generated overview files raise cost without raising success, and outdated instructions are obeyed (F1.13, F1.17, F2.15) [vibemembench2026, gloaguen2026agentsmd, xu2026precedence].
- X3 Change fails silently: updates are omitted far more often than garbled, stating the new fact does not mean using it, and a conflict that the agent notices is still resolved the wrong way (F2.7, F2.8, F2.15) [halumem2025, stale2026, xu2026precedence].
- X4 The measured fixes are explicit and cheap, and each rests on one study: a precedence sentence, arbitration when a fact is written, naming the type of conflict, one consolidated brief (F2.16, F2.10, F2.22, F2.4) [xu2026precedence, stale2026, cattan2025dragged, laban2025lost].
- X5 Structure, not headcount, decides whether more actors help, for people and for agents alike (F3.4, F3.17) [synergy2026, kim2025scaling].
- X6 The recurring working pattern for several agents is one writer and several readers or reviewers; it is a vendor claim that converged from opposite starting positions between 2025-06-12 and 2026-04-22 (F3.19 to F3.22) [cognition2025multiagents, anthropic2025multiagent, langchain2025multiagent, cognition2026multiagents].
- X7 Verification is the scarce resource: about half of the agent work that passes tests would not be merged, and most agent pull requests in popular repositories get no review (F4.19, F3.14) [metr2026mergeable, reviews2026].
- X8 Self-grading is unreliable according to a vendor claim of 2026-03-24, which matches the independent gap between tests and acceptance (F3.23, F4.18) [anthropic2026harnessdesign, metr2025holistic].
- X9 Self-reports overstate gains: developers believed they were 20% faster while measured 19% slower, so any POC has to time its tasks (F4.1) [becker2025rct].
- X10 Gains depend on who and what: larger for less experienced people and for assisted steps, smaller or negative for experienced people on familiar work and for whole tasks handed over and checked afterwards (F4.24, F4.26) [brynjolfsson2025genai, becker2025rct, wang2025agentswork].
- X11 Speed comes first and debt stays: output rises in the first month and fades after two, while complexity and warnings remain higher (F4.6) [he2025cursor].
- X12 Review load grows with output according to vendor claims of 2025-07-23 and 2026-03-10: larger pull requests, longer review, heavier load on reviewers (F4.11, F4.14) [faros2025paradox, dora2026tensions].
- X13 Answers have a shelf life: time horizons doubled in 89 to 207 days depending on the period measured, and a trial result of 2025-07-10 was no longer measurable by 2026-02-24 (F5.1, F5.2, F4.2) [kwa2025horizon, metr2026th11, metr2026uplift].
- X14 Most practical guidance is vendor-written and unmeasured, and independent measurement often disagrees with it (C1.2, C1.5, C4.3) [hu2025memoryagentbench, gloaguen2026agentsmd, he2025cursor].
- X15 The whole is unstudied: no source read combines many sessions, several people and changing information; the benchmarks of real work leave out team work, client interaction and multi-turn collaboration (F6.7) [mazeika2025rli, patwardhan2025gdpval, metr2026thlimits].

## Reading for one part-time owner (inferences to test, not proven recipes)

- P1 Keep three plain files per project (a short brief, a dated decision log in which a new entry names what it replaces, a progress file) and reload them at the start of each session (X1, X3) [wu2024longmemeval, stale2026].
- P2 Keep standing instructions short and limited to what the agent cannot find in the project, add one precedence sentence, and audit them on a schedule (F1.17, F2.16, F2.18) [gloaguen2026agentsmd, xu2026precedence, lessons2026].
- P3 Give requirements as one consolidated brief, and restart from a written hand-off instead of patching a long conversation (F2.4, F5.6) [laban2025lost, sinha2025illusion].
- P4 Use extra agents for reading and reviewing, and keep writing in one thread (X5) [kim2025scaling].
- P5 Do not accept on tests alone, keep changes small, and plan human review time (X7, X11) [metr2026mergeable, he2025cursor].
- P6 Delegate the steps that are quick to check and keep the rest (F3.9, F3.11) [wang2025agentswork, huang2025control].
- P7 Time the work instead of trusting impressions, and repeat runs before trusting a set-up (X9, F5.8) [becker2025rct, yao2024taubench].

## Evidence gaps

- G1 No study or benchmark read follows one real project across many sessions with several people and changing information (X15) [mazeika2025rli, metr2026thlimits].
- G2 The fixes for change and contradiction rest on single preprints of 2026 and need replication (F2.10, F2.16) [stale2026, xu2026precedence].
- G3 Human attention time is seldom measured, and time logging breaks down when agents run side by side (F4.2) [metr2026uplift].
- G4 No randomized measurement with a working control group exists for the coding agents of 2026 (F4.2) [metr2026uplift].

## Testable hypotheses

H1: On tasks that depend on earlier sessions, an agent that reloads a short brief, a dated decision log and a progress file at the start of each session reaches a success rate (%) at least equal to the same agent with a specialised memory product, at a lower token cost per session. Rests on F1.11 (vendor claim), F1.12, F1.13, C1.2 and [hu2025memoryagentbench, vibemembench2026, he2026memoryarena].

H2: A context file limited to instructions the agent cannot derive from the project, under 200 lines, gives the same task success (%) at a lower cost per task (USD) than a long generated overview file. Rests on F1.16, F1.17, F1.19 (vendor claim), C1.4 and [gloaguen2026agentsmd, lulla2026agentsmd].

H3: Starting each session fresh from a written hand-off gives fewer repeated errors per task than continuing one long compacted session. Rests on F1.2, F1.23 (vendor claim), F2.4, F5.6 and [wu2024longmemeval, laban2025lost, sinha2025illusion].

H4: A dated decision log in which each new entry names the entries it replaces lowers the stale-answer rate (%) on questions about changed facts, compared with append-only notes. Rests on F2.7, F2.8, F2.10 and [stale2026, halumem2025, hu2025memoryagentbench].

H5: One explicit precedence sentence in the standing instructions (which source wins when two disagree, and report the conflict) raises the share of correct choices on seeded contradictions by at least 30 percentage points over no rule. Rests on F2.15, F2.16, F2.19 and [xu2026precedence, manyih2026].

H6: A scheduled audit pass over instruction and memory files finds at least 40% of seeded stale statements with at least 90% precision, while the same agent doing ordinary tasks corrects none of them. Rests on F2.17, F2.18 and [lessons2026, staleinstr2026].

H7: Requiring the agent to list conflicts between a new input and the stored project state before acting raises the share of seeded contradictions reported to the human (%), compared with acting directly. Rests on F2.2, F2.17, F2.22, C2.1 and [cattan2025dragged, staleinstr2026, xu2026precedence].

H8: Giving the agent all known requirements as one consolidated, updated brief gives a higher task success (%) and a smaller spread between repeated runs than giving the same information over several turns. Rests on F2.4 and [laban2025lost].

H9: With two or three agents, parallel read-only helpers plus one writing agent give more accepted results per million tokens than several agents writing in parallel. Rests on F3.17, F3.19 to F3.22 (vendor claims), C3.1 and [kim2025scaling, cemri2025mast].

H10: A reviewer agent with a clean context plus executable tests finds more seeded defects per change than the producing agent reviewing its own work. Rests on F3.22 and F3.23 (vendor claims), F4.18, F4.19 and [metr2025holistic, metr2026mergeable, hong2024metagpt].

H11: The owner's self-estimated time saving exceeds the measured saving (minutes per task) on the owner's own tasks. Rests on F4.1, C4.2 and [becker2025rct, metr2026uplift].

H12: Capping the size of each agent change lowers human review minutes per accepted change and the rework rate (%), compared with uncapped changes. Rests on F4.6, F4.11 and F4.14 (vendor claims), F5.9 and [he2025cursor, slopcodebench2026, metr2026mergeable].

H13: Delegating only the steps whose result the human can check quickly gives a net saving in human minutes per task, while handing over whole tasks and checking afterwards does not. Rests on F3.9, F3.11, F4.22 and [wang2025agentswork, huang2025control, patwardhan2025gdpval, vaccaro2024combinations].

H14: With two or more people, a shared dated project record with a named owner per decision, kept next to personal agent settings, gives fewer coordination failures per task than private agent memories alone. Rests on F3.4, F3.5, F3.6 and [synergy2026, lehmann2026collabdoc, rezazadeh2025collabmem].

H15: On the POC task set, success on all of five repeated runs is at least 15 percentage points below average single-run success. Rests on F5.7, F5.8, F6.14 and [yao2024taubench, backlund2025vending].
