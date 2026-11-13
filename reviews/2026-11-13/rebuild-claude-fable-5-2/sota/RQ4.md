# RQ4 (core): What does working with AI agents measurably change in speed, quality and cost, and under which conditions?

Status on 2026-11-13: contested. Measured effects on speed run from 19% slower to 50% more output, depending on task, person, tool generation and measure [becker2025rct, ju2025collaborating, he2025cursor].

A † marks a figure taken from a part of a paper that the reading tool summarised instead of quoting, for example the p-value of [paradis2024google]; re-check it against the PDF before reuse.

## Short answer

- Measured speed effects differ in sign: experienced developers on their own code were 19% slower with the tools of early 2025, while other settings show gains of 15% to 50% [becker2025rct, brynjolfsson2025genai, ju2025collaborating].
- What people believe is higher than what is measured [becker2025rct].
- Gains are larger for less experienced people and for work the tool does well; handing over a whole task and checking afterwards can cost time [brynjolfsson2025genai, wang2025agentswork, vaccaro2024combinations].
- Costs move to quality and review: complexity and warnings rise and stay, and agent work that passes tests is often not acceptable to maintainers [he2025cursor, metr2026mergeable].
- No reliable randomized measurement of autonomous coding agents exists for the tools of 2026: the one attempted lost its control condition [metr2026uplift].

## Findings

### Randomized and quasi-experimental studies

- F4.1 Randomized trial with experienced developers (METR, published 2025-07-10; 16 developers, 246 tasks of about 2 hours in repositories they had worked on for 5 years on average, data collected in the first half of 2025): tasks took 19% longer when AI was allowed (95% CI +2% to +39%, interval published on 2026-02-24); before the tasks the developers expected to need 24% less time and afterwards they still believed they had needed 20% less; outside experts had forecast 38% to 39% less [becker2025rct, metr2026uplift].
- F4.2 Follow-up by the same group (2026-02-24; 57 developers, 143 repositories, over 800 tasks, started in the second half of 2025): estimated change in task time of -18% (CI -38% to +9%) for the 10 returning developers and -4% (CI -15% to +9%) for 47 new ones; METR calls its own signal unreliable because 30% to 50% of developers withheld tasks they did not want to do without AI, pay fell from 150 to 50 USD per hour, and time is hard to log when agents run side by side; its reading is that developers are probably faster than in early 2025, on "only very weak evidence" for the size [metr2026uplift].
- F4.3 Randomized trial inside one company (ICSE 2025, first posted 2024-10-16; vendor-affiliated authors testing their employer's internal code-completion tools, not agents; 96 engineers, one task): about 21% less time with AI, "although our confidence interval is large" (†p = 0.086) [paradis2024google].
- F4.4 Customer support (Quarterly Journal of Economics 2025, first posted 2023-04-23; 5,172 support workers with an AI assistant, not an autonomous agent): 15% more issues resolved per hour on average, about 30% more for the least skilled, minimal change for the most experienced together with "a small decrease in the quality of conversations"; workers with two months of tenure and the assistant performed like unassisted workers with more than six months [brynjolfsson2025genai].
- F4.5 Learning a new tool (2026-01-28; randomized experiment, 52 participants, vendor-affiliated authors): the group with AI scored 17% lower on a comprehension quiz (d = 0.738, p = 0.010) with no significant saving in time; the participants who scored well with AI used it to build understanding [shen2026skills].
- F4.6 Open-source projects adopting an AI coding tool (MSR 2026, first posted 2025-11-06, version 3 of 2026-01-26; 806 adopting repositories against 1,380 matched ones, data from 2024 and 2025): lines added rise 3 to 5 times in the first month and the "gains dissipate after two months"; static-analysis warnings rise by about 30% and code complexity by about 41% and stay up; the authors identify both as "major factors driving long-term velocity slowdown" [he2025cursor].
- F4.7 Agents against human workers (2025-10-26; 16 work tasks): agents were 88.3% faster and 90.4% to 96.2% cheaper with lower quality; AI assisting steps of human work raised efficiency by 24.3%, while AI doing the whole task with human checking slowed the human by 17.7% [wang2025agentswork].
- F4.8 Pairs (first posted 2025-03-23, version 4 of 2026-10-15; 2,234 participants): human and AI pairs produced 50% more advertisements per worker than human pairs, with better text and worse images [ju2025collaborating].
- F4.9 One-day product workshops (blog account by a co-author, 2025-03-22; 776 professionals): individuals with AI gained 0.37 standard deviations in quality, and groups with AI used 12% to 16% less time [mollick2025cybernetic].
- F4.10 Meta-analysis (2024-10-28; 106 experiments): a person with AI beats the person alone (g = 0.64) and loses to the better of person and AI alone (g = -0.23) [vaccaro2024combinations].

### Telemetry and surveys published by vendors

- F4.11 Vendor claim (Faros, telemetry report of 2025-07-23; over 10,000 developers in 1,255 teams): teams with high AI adoption complete 21% more tasks and merge 98% more pull requests, while review time rises by 91%, pull-request size by 154% and bugs per developer by 9%; "we observed no significant correlation between AI adoption and improvements at the company level" [faros2025paradox].
- F4.12 Vendor claim (Cursor, 2025-11-11, reporting a university researcher's study of its users): merged pull requests rose 39% against comparison organisations after the agent became the default mode; the revert rate did not change significantly; more experienced developers accepted more agent output and planned more often before generating code [cursor2025productivity].
- F4.13 Vendor claim (DORA survey announcement, 2025-09-23; nearly 5,000 respondents): 90% use AI at work, more than 80% believe it raised their productivity, 30% report little or no trust in AI-generated code; AI adoption goes with higher delivery throughput and product performance and with lower delivery stability; teams with loosely coupled systems and fast feedback gain, others "see little or no benefit" [dora2025].
- F4.14 Vendor claim (DORA post, 2026-03-10; 1,110 open survey answers from one company's engineers): "higher AI adoption is associated with an increase in both software delivery throughput and software delivery instability"; speed gains for an author "frequently translate into a significantly increased cognitive load for the reviewer"; advice: small batches and automated tests [dora2026tensions].
- F4.15 Press account (2026-05-11) of the DORA report on return on investment, which was not read itself: an illustrative model gives a first-year return of 39% after a "temporary productivity dip", and the report calls its own numbers "a high-uncertainty estimate" [infoq2026doraroi].
- F4.16 Vendor claim (Stack Overflow survey post, 2026-10-06; over 30,000 respondents): 73% of users of AI coding assistants or agents use them daily, 62% of all respondents view AI at least somewhat positively, and trusting AI output "requires source attribution (93%)" [stackoverflow2026].
- F4.17 Vendor claim (Anthropic, internal survey of 2025-12-02; 132 respondents): self-reported productivity gain of 50%; 27% of AI-assisted work "consists of tasks that wouldn't have been done otherwise" [anthropic2025work].

### Quality and cost of unattended output

- F4.18 Passing tests is not acceptance (METR, 2025-08-13; 18 real tasks, one agent): of 15 agent pull requests reviewed by hand "none of them are mergeable as-is"; fixing them would take 42 minutes on average, 26 minutes for those that passed the tests [metr2025holistic].
- F4.19 Same question at larger scale (METR, 2026-03-10; 296 agent pull requests from 5 models judged by 4 maintainers of 3 projects): "roughly half of test-passing SWE-bench Verified PRs" would not be merged; the automated pass rate is about 24.2 percentage points above the maintainers' merge rate [metr2026mergeable].
- F4.20 Acceptance in open repositories (2025-07-20; 456,535 agent pull requests): 38.2% to 65.3% are accepted, depending on the agent, against 76.8% for humans [li2025aiteammates].
- F4.21 Whole freelance projects (2025-10-30; 240 projects with a mean of 28.9 hours of human work): the best agent delivered acceptable work on 2.5% of projects [mazeika2025rli].
- F4.22 One-shot expert tasks (GDPval, ICLR 2026, first posted 2025-10-05; vendor-affiliated authors): the best model's deliverable was judged as good as or better than the expert's in 47.6% of cases; counted naively a model is about 90 times faster and 474 times cheaper than an expert, and once expert review and fixes are counted the saving is about 1.39 times in time and 1.63 times in cost [patwardhan2025gdpval].
- F4.23 Vendor claim (Anthropic, 2025-06-13 and 2026-02-05): a multi-agent research system uses about 15 times the tokens of a chat; a compiler of about 100,000 lines built by 16 agents cost just under 20,000 USD [anthropic2025multiagent, anthropic2026ccompiler].

### Conditions that change the sign of the effect

- F4.24 Experience: gains concentrate among the least skilled in support work (2023-04-23), while experienced developers on familiar code were slowed (2025-07-10) [brynjolfsson2025genai, becker2025rct].
- F4.25 Relative strength: the combination gains when the person alone is better than the AI alone and loses when the AI alone is better (2024-10-28) [vaccaro2024combinations].
- F4.26 Mode of use: assisting steps helps, while handing over whole tasks and checking afterwards slows the person (2025-10-26) [wang2025agentswork].
- F4.27 Time: the output gain fades within two months while the added complexity stays (first posted 2025-11-06) [he2025cursor].
- F4.28 Tool generation: the same research group measured a slowdown with the tools of early 2025 and believes in a speed-up with the tools of late 2025 (2026-02-24) [metr2026uplift].
- F4.29 Organisation: according to vendor claims, gains need fast feedback loops and loosely coupled systems (2025-09-23) and do not show at company level (2025-07-23) [dora2025, faros2025paradox].

## Contradictions (both versions kept, dated)

- C4.1 Speed for experienced developers: 19% slower (2025-07-10); probably faster but not measurable (2026-02-24); 39% more merged pull requests (vendor claim, 2025-11-11); gains that fade after two months (first posted 2025-11-06) [becker2025rct, metr2026uplift, cursor2025productivity, he2025cursor].
- C4.2 Belief against measurement: developers believed they were 20% faster while measured 19% slower (2025-07-10); more than 80% of survey respondents believe AI raised their productivity (vendor claim, 2025-09-23); engineers at one vendor self-report a 50% gain (vendor claim, 2025-12-02) [becker2025rct, dora2025, anthropic2025work].
- C4.3 Quality: revert rate unchanged (vendor claim, 2025-11-11); warnings up about 30% and complexity up about 41% (first posted 2025-11-06); bugs per developer up 9% (vendor claim, 2025-07-23); pull requests of similar quality with and without AI in the randomized trial (2025-07-10) [cursor2025productivity, he2025cursor, faros2025paradox, becker2025rct].
- C4.4 Team level against company level: no significant correlation at company level (vendor claim, 2025-07-23) against a positive relation with throughput and product performance (vendor claim, 2025-09-23) [faros2025paradox, dora2025].
- C4.5 Who gains: the least experienced (2023-04-23) against more experienced developers accepting more agent output (vendor claim, 2025-11-11) [brynjolfsson2025genai, cursor2025productivity].
- C4.6 Near parity or near zero: 47.6% wins or ties against experts on one-shot tasks (2025-10-05) against 2.5% of whole projects delivered acceptably (2025-10-30) [patwardhan2025gdpval, mazeika2025rli].

## Gaps

- No randomized trial of autonomous coding agents with a working control group was found for the tools of 2026; the attempted one lost the tasks of participants who refused to work without AI [metr2026uplift].
- No measurement was found on projects that span many sessions with several people: trial tasks last about 2 hours, the freelance benchmark leaves out team projects and client interaction, and the expert-task benchmark is one-shot [becker2025rct, mazeika2025rli, patwardhan2025gdpval].
- Human attention time (prompting, waiting, checking) is seldom the outcome, and time logging breaks down when several agents run at once [metr2026uplift].
