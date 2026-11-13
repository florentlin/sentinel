# RQ1 (core): How can an AI agent carry the state of a project across many sessions?

Status on 2026-11-13: contested. Independent benchmarks agree on the problem and disagree with vendors on the value of specialised memory products [wu2024longmemeval, hu2025memoryagentbench, vibemembench2026].

A † marks a figure taken from a part of a paper that the reading tool summarised instead of quoting, for example the per-system averages of [hu2025memoryagentbench]; re-check it against the PDF before reuse.

## Short answer

- One long conversation is not a store: accuracy falls when the whole history sits in the context window, by 30% to 55% in one benchmark [wu2024longmemeval].
- Specialised memory products do not reliably beat simple baselines (plain retrieval, the full history when it fits, or no memory at all) in independent tests [hu2025memoryagentbench, he2026memoryarena, vibemembench2026].
- The practice most often recommended is to write project state to plain files (progress notes, task list, tests, version history) and reload them at the start of each session; this is a vendor claim without a published controlled test [anthropic2025harness, anthropic2025contexteng, manus2025context].
- Context files have mixed measured effects: faster runs in one study, higher cost and no gain in success in another [lulla2026agentsmd, gloaguen2026agentsmd].

## Findings

### The problem

- F1.1 Sessions do not share a conversation: vendor documentation describes instruction files and agent-written notes as the two things loaded at the start of every session, and treats them "as context, not enforced configuration" (vendor claim, page read on 2026-11-13) [claudecode2026memory].
- F1.2 LongMemEval (ICLR 2025, first posted 2024-10-14; 500 questions on five abilities: information extraction, multi-session reasoning, knowledge updates, temporal reasoning, abstention): GPT-4o scores 87.0% when given only the relevant sessions and 60.6% when given the full history of about 115,000 tokens; Llama 3.1 70B goes from 74.4% to 33.4% [wu2024longmemeval].
- F1.3 Same benchmark, commercial assistants tested in 2024 on 97 questions: ChatGPT 57.7% and Coze 33.0%, against 91.8% for GPT-4o reading the same sessions offline [wu2024longmemeval].
- F1.4 Retrieval is not enough: "Even with perfect memory recall, accurately utilizing retrieved items is non-trivial"; a structured reading format adds up to 10 points [wu2024longmemeval].
- F1.5 LoCoMo (ACL 2024, first posted 2024-02-27; conversations of up to 35 sessions): human F1 87.9 against 32.1 for GPT-4-turbo and 37.8 for GPT-3.5-turbo-16K; long-context models and retrieval "still substantially lag behind human performance" [maharana2024locomo].
- F1.6 Longer input lowers performance (vendor claim, technical report of 2025-07-14 on 18 models): "model performance consistently degrades with increasing input length"; one distractor passage already lowers accuracy; on LongMemEval, prompts of about 300 focused tokens do better than the full prompts of about 113,000 tokens [chroma2025contextrot].
- F1.7 Recall benchmarks overstate usefulness in agent work: MemoryArena (ICML 2026, first posted 2026-02-18; tasks whose later sessions depend on earlier ones, 57 action steps on average) finds that "agents with near-saturated performance on existing long-context memory benchmarks like LoCoMo perform poorly in our agentic setting"; †reported success rates stay at or below about 0.20 for long-context, retrieval and memory-system agents [he2026memoryarena].

### Mechanisms and their measured effect

- F1.8 Paging between context and stores (MemGPT, 2023-10-12): the model moves information between a fixed working context, a searchable log of past messages and an archive; on a multi-session chat test GPT-4 rose from 32.1% (with a lossy summary of past sessions) to 92.5%; limit stated by the authors: the agent "will often stop paging through retriever results before exhausting the retriever database" [packer2023memgpt].
- F1.9 Extract-and-update memory service (vendor claim, Mem0, 2025-04-28): a model chooses ADD, UPDATE, DELETE or NOOP for each extracted fact; the abstract reports a 26% relative gain over OpenAI's memory feature on LoCoMo and 91% lower tail latency than sending the full history; †in the same paper the full-history baseline scores higher (72.90) than both Mem0 variants (68.44 and 66.88) [chhikara2025mem0].
- F1.10 Temporal knowledge graph (vendor claim, Zep, 2025-01-20): on LongMemEval with gpt-4o, 71.2% against 60.2% for the full history, with about 1,600 context tokens instead of 115,000 and 2.58 s instead of 28.9 s; one question type fell from 94.6% to 80.4% [rasmussen2025zep].
- F1.11 Plain files and ordinary tools (vendor claim, Letta, 2025-08-12): an agent with grep, search and open tools over conversation files scored 74.0% on LoCoMo with gpt-4o-mini, above the 68.5% Mem0 reported for its best variant; "even simple filesystem tools are sufficient to perform well on retrieval benchmarks such as LoCoMo" [letta2025filesystem].
- F1.12 Independent comparison (MemoryAgentBench, first posted 2025-07-07, version 4 of 2026-06-28; four competencies: accurate retrieval, test-time learning, long-range understanding, selective forgetting): the tested methods "fall short of mastering all four competencies"; †average scores: long-context GPT-5-mini 60.6, keyword retrieval (BM25) 41.5, MIRIX 37.7, MemGPT 28.3, Zep 24.0, Mem0 21.1 [hu2025memoryagentbench].
- F1.13 Memory for coding agents (VibeMemBench, 2026-09-20; 111 tasks from 90 repositories, each run with memory on and off): experience already verified as useful and injected directly raised task resolution on four of five models by 1.1 to 4.5 percentage points (the reported intervals include zero) and lowered the number of steps on all five; when four memory systems had to build and retrieve that experience themselves, "eleven of twelve solver and system pairings fail to exceed the matched memory-off baseline"; one pairing was significantly worse (Mem0, 5.5 points lower), and irrelevant memory cost 3.4 points [vibemembench2026].
- F1.14 Notes that are edited, not regenerated (ACE, ICLR 2026, first posted 2025-10-06): an itemised playbook updated by small additions beats rewriting the whole context; in the authors' example a rewrite shrank a context from 18,282 to 122 tokens and accuracy fell from 66.7 to 57.1, below the 63.7 obtained with no adaptation; reported gain of 10.6% on agent tasks [zhang2025ace].
- F1.15 Memory operations add their own errors (HaluMem, 2025-11-05): hallucinations "accumulate during the extraction and updating stages" and carry into answers; †on the long test set one system stored 3.23% of the facts it should have stored [halumem2025].

### Context files

- F1.16 Efficiency study (first posted 2026-01-28, version 2 of 2026-03-30; one agent, 124 small pull requests in 10 repositories, run with and without AGENTS.md): median run time fell from 98.57 s to 70.34 s (28.64% lower) and mean output tokens fell by 20.08%; total tokens did not change significantly; correctness was not evaluated [lulla2026agentsmd].
- F1.17 Success-and-cost study (first posted 2026-02-12, version 3 of 2026-09-29; four agent and model pairs; 138 tasks from 12 repositories with developer-written files plus 300 SWE-bench Lite tasks): "providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average" (p from 0.21 to 0.87 for the differences in resolution rate); agents follow the files, which leads to more exploration and testing; repository overviews "are not helpful"; the authors keep such files for "specifying non-standard coding practices", advise limiting human-written files to instructions not already in the repository, and advise leaving out model-generated files [gloaguen2026agentsmd].
- F1.18 What such files contain (2025-11-17; 2,303 files from 1,925 repositories): median length 335 to 535 words; they "evolve like configuration code through frequent, small additions"; most frequent content: testing 75.9%, implementation details 70.8%, architecture 68.1%; least frequent: security 14.8% and performance 14.5% [chatlatanagulchai2025readmes].
- F1.19 Vendor documentation (vendor claim, page read on 2026-11-13): people write CLAUDE.md files at organisation, user and project level (the project file is shared through version control); the agent writes its own notes, of which the first 200 lines or 25 KB load each session and which stay on one machine; advice: keep each file under 200 lines [claudecode2026memory].

### Harness practices (vendor posts)

- F1.20 Vendor claim (Anthropic, 2025-11-26): a first "initializer" session writes a set-up script, a progress file and a list of over 200 features all marked failing; each following session reads the progress file and the version history, runs a basic test, completes one feature, commits and updates the progress file; the feature list is JSON and agents may only change its "passes" field; no benchmark numbers [anthropic2025harness].
- F1.21 Vendor claim (Anthropic, 2025-09-29): three levers for long tasks: compaction (keep architectural decisions, unresolved bugs and implementation details), structured notes kept outside the context window, and sub-agents that return summaries of 1,000 to 2,000 tokens; aggressive compaction can lose "subtle but critical context"; no measurements [anthropic2025contexteng].
- F1.22 Vendor claim (Anthropic, 2025-09-29): a file-based memory tool with automatic clearing of old tool results improved an internal agentic-search evaluation by 39% over baseline (29% for clearing alone) and cut token use by 84% in a 100-turn web-search evaluation; the data sets are not described [anthropic2025ctxmgmt].
- F1.23 Vendor claim (Anthropic, 2026-03-24): with one model generation compaction was not enough and full context resets with file hand-offs were needed; with the next generation the problem largely disappeared and resets were dropped [anthropic2026harnessdesign].
- F1.24 Vendor claim (Manus, 2025-07-18): treat the file system as "unlimited in size, persistent by nature"; keep the start of the prompt stable so cached input is reused (0.30 against 3 USD per million tokens); rewrite the to-do list at each step to keep the goal in view; no measurements [manus2025context].

### Surveys

- F1.25 A survey of 2026-03-08 models memory as a write, manage and read loop with five families of mechanism (compression in context, retrieval stores, reflection, hierarchical virtual context, learned management); †it finds no standard evaluation harness and little reporting of efficiency [du2026memorysurvey].
- F1.26 A survey of 2026-06-29 covering 435 works treats memory as one part of persistent state next to task ledgers, permissions, commitments and audit records; the literature "concentrates more heavily on accumulating and retrieving state" than on governing it (†retrieval 269 works, writing 200, forgetting 66, rollback 27) [ding2026alwayson].

## Contradictions (both versions kept, dated)

- C1.1 Zep's LoCoMo score: 65.99% according to Mem0 (vendor claim, 2025-04-28) against 75.14% ± 0.17 according to Zep's own re-run (vendor claim, 2025-05-06), which blames Mem0's set-up of Zep [chhikara2025mem0, zep2025mem0reply].
- C1.2 Value of memory products: gains reported by the vendors of Mem0 (vendor claim, 2025-04-28) and Zep (vendor claim, 2025-01-20) against independent results at or below simple baselines on 2025-07-07, 2026-02-18 and 2026-09-20 [chhikara2025mem0, rasmussen2025zep, hu2025memoryagentbench, he2026memoryarena, vibemembench2026].
- C1.3 Files against products: 74.0% for file tools (vendor claim, Letta, 2025-08-12) against 68.5% reported for Mem0's best variant (vendor claim, 2025-04-28); Zep adds (vendor claim, 2025-05-06) that Mem0's own tables show the full history beating Mem0 [letta2025filesystem, chhikara2025mem0, zep2025mem0reply].
- C1.4 Context files: run time 28.64% lower (2026-01-28) against cost over 20% higher with no gain in success (2026-02-12, version 3 of 2026-09-29); the studies differ in agents (one against four), tasks (small pull requests against benchmark issues) and outcome (efficiency only against success and cost) [lulla2026agentsmd, gloaguen2026agentsmd].
- C1.5 Guidance against measurement: vendor documentation recommends maintaining instruction files (vendor claim, page read on 2026-11-13), while the study of 2026-02-12 states that its results run against such recommendations for generated files [claudecode2026memory, gloaguen2026agentsmd].
- C1.6 Compaction: presented as a first lever on 2025-09-29 and reported as insufficient for one model on 2026-03-24, both vendor claims by the same company [anthropic2025contexteng, anthropic2026harnessdesign].
- C1.7 Zep on LongMemEval: 71.2% and above the full history (vendor claim, 2025-01-20) against †an average of 24.0 across tasks, below keyword retrieval at 41.5, in the independent benchmark (version 4 of 2026-06-28) [rasmussen2025zep, hu2025memoryagentbench].

## Gaps

- No study was found that follows one real project over many sessions and compares continuity mechanisms: the benchmarks use synthetic chats or single-user agent tasks [wu2024longmemeval, maharana2024locomo, he2026memoryarena, vibemembench2026].
- The harness practices (progress file, feature list, initializer session) have no published controlled measurement; they remain a vendor claim [anthropic2025harness].
- LoCoMo is a weak yardstick according to a vendor claim of 2025-05-06: its conversations of 16,000 to 26,000 tokens fit in a context window and it has no knowledge-update questions [zep2025mem0reply].
- Human time (re-explaining, checking what the agent remembered) is not an outcome in the memory studies read; †efficiency in general is rarely reported [du2026memorysurvey].
