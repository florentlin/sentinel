"""Assemble the public source register and search log from the reading ledgers."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ledgers = [ROOT / "research" / f"RQ{i}-sources.json" for i in range(1, 5)]
sources = [source for path in ledgers for source in json.loads(path.read_text(encoding="utf-8-sig"))]
assert len({s["key"] for s in sources}) == len(sources), "Duplicate source key"
sources.sort(key=lambda s: s["key"])


def clean(value):
    return str(value).replace("|", "/").replace("\n", " ")


counts = Counter(s["level"] for s in sources)
lines = [
    "# Sources",
    "",
    "Cutoff and access date: 2026-11-13. One row represents one distinct retained work or documentation page; alternate versions of the same paper count once. Rejected discovery candidates are recorded in `search-log.md`, not represented as read evidence here.",
    "",
    "Levels follow the brief: A peer-reviewed; B preprint, public benchmark, or independent research; C official or vendor source; D community or press. Publication level is separate from causal strength and independence. Corporate authorship is flagged even when a paper is A or B. Official documentation establishes described capabilities, not independent performance validation.",
    "",
    "`yes` means substantive original sections were opened and read, beyond discovery snippets or an abstract alone. Reading scopes, limitations, version checks, and relevant anchors are recorded in `research/RQn-sources.json` and `research/RQn-notes.md`. Code and experiments were not replicated.",
    "",
    "Dates identify publication, the version read, a verified conference interval, or explicitly the access date when a publication day is unavailable. A revision date is not presented as the proceedings publication date. All sources were accessed on 2026-11-13.",
    "",
    f"Retained corpus: {len(sources)} sources; " + "; ".join(f"{level}={counts[level]}" for level in "ABCD") + ".",
    "",
    "| key | title and URL | date | type | level | read |",
    "| --- | --- | --- | --- | --- | --- |",
]
for source in sources:
    kind = source["type"]
    if source.get("vendor_claim") and "vendor" not in kind.lower():
        kind += "; vendor-affiliated"
    title = f'[{clean(source["title"])}]({source["url"]})'
    earlier_versions = {
        "M07": ("2026-09-01", "https://arxiv.org/html/2609.01836v1"),
        "E06": ("2026-01-20", "https://arxiv.org/html/2601.13597v1"),
        "E11": ("2026-07-02", "https://arxiv.org/html/2607.01904v1"),
    }
    if source["key"] in earlier_versions:
        earlier_date, earlier_url = earlier_versions[source["key"]]
        title += f" ([earlier v1, {earlier_date}, also read]({earlier_url}))"
    lines.append("| " + " | ".join([source["key"], title, clean(source["date"]), clean(kind), source["level"], source["read"]]) + " |")
(ROOT / "sources.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

log = [
    "# Search log",
    "",
    "Research date: 2026-11-13. Each dated query entry records an actual web search, candidate sources, and retained/rejected dispositions. Queries are reproduced as issued, including older years used to find foundational work. Domain filters, when used, are stated. Discovery summaries were not counted as completed readings.",
    "",
    "This is a purposive scoping search, not an exhaustive database export. Entries identify screened candidates relevant to inclusion decisions; duplicate mirrors, secondary summaries and unrelated results are grouped where appropriate. Direct URL openings, citation following and additional reading ranges are retrieval operations; explicitly logged retrieval entries appear after the query sections. Additional reading anchors and failed accesses are in `research/*-notes.md`.",
]
retrievals = []
query_count = 0
for i in range(1, 5):
    entries = (ROOT / "research" / f"RQ{i}-search-log.md").read_text(encoding="utf-8-sig").splitlines()
    log += ["", f"## RQ{i} search queries", ""]
    for line in entries:
        if not re.match(r"^\d{4}-\d{2}-\d{2}\s*\|", line):
            continue
        if any(label in line for label in ("Direct open:", "Parent-supplied primary discovery:", "Version and metadata checks:")):
            retrievals.append(line)
        else:
            log += [line, ""]
            query_count += 1
log += ["## Explicitly logged direct retrievals", ""]
for line in retrievals:
    log += [line, ""]
log += [f"Recorded discovery queries: {query_count}. Independent audit passes opened existing primary-source URLs and issued no new discovery queries."]
(ROOT / "search-log.md").write_text("\n".join(log).rstrip() + "\n", encoding="utf-8")
print(f"Wrote sources.md ({len(sources)} sources) and search-log.md ({query_count} queries).")
