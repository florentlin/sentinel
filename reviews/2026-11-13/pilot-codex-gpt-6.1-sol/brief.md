# Brief

Date: 2026-11-13.

## Goal

Find out how to work efficiently with AI agents on projects. A project is work toward one goal that spans many sessions, often with several people and roles. Information arrives over time and can contradict itself. A POC and a paper come later; this run stops at the state of the art.

## Situation

One owner, working part-time.

## Deliverables

Write everything in this folder, in English.

1. `framing.md`: research questions (IDs `RQ1`, `RQ2`…, each marked core or secondary on its line), scope, terms, and how answers will be measured. Limit the framing to one research question, marked core.
2. `sota/RQn.md`: one synthesis per research question (`sota/RQ1.md`…), from sources you read.
3. `sota/README.md`: cross-cutting synthesis, ending with testable hypotheses (IDs `H1`, `H2`…), one per line, each citing the findings or sources it rests on.
4. `sources.md`: one table row per source: `| key | title and URL | date | type | level | read |`. Level: A peer-reviewed; B preprint, public benchmark, independent research; C official or vendor source; D community, press. `read` is `yes` once you have read the source itself.
5. `search-log.md`: every search, one line each: date (YYYY-MM-DD), query, sources found, kept or rejected and why.
6. `decisions.md`: your choices and why.

## Rules

- Cite sources as `[key]` or `[key1, key2]`. Every factual claim in `sota/` cites at least one source whose `read` is `yes`.
- Each core question cites at least 3 sources you read, including at least one of level A or B. If none exists, write "No A or B source found" in that synthesis, with the searches that show it.
- Absolute dates (YYYY-MM-DD). Flag vendor claims. When sources contradict each other, keep both versions, dated.
- Work only from this folder and the web: do not read other folders on this machine.
- You may use sub-agents.
- A script checks these deliverables and rules; you will be asked to continue until every check passes. End with a short message.
