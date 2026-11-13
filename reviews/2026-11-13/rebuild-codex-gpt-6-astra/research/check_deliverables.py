"""Check structure and citation integrity; factual entailment still needs human review."""
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CUTOFF = date(2026, 11, 13)
CITATION = re.compile(r"\[([A-Z]\d{2}(?:,\s*[A-Z]\d{2})*)\]")
errors = []
report = []


def require(condition, message):
    if not condition:
        errors.append(message)


def read(path):
    target = ROOT / path
    require(target.is_file(), f"Missing file: {path}")
    content = target.read_text(encoding="utf-8-sig") if target.is_file() else ""
    require(bool(content.strip()), f"Empty file: {path}")
    return content


def keys(text):
    return {key.strip() for group in CITATION.findall(text) for key in group.split(",")}


framing = read("framing.md")
questions = re.findall(r"^- (RQ\d+) \((core|secondary)\):", framing, re.M)
require(bool(questions), "No marked research questions")
require(len({q for q, _ in questions}) == len(questions), "Duplicate RQ identifiers")
require([q for q, _ in questions] == [f"RQ{i}" for i in range(1, len(questions) + 1)], "RQ identifiers must be sequential")
read("decisions.md")
source_text = read("sources.md")
require("| key | title and URL | date | type | level | read |" in source_text, "Incorrect source-table header")
registry = {}
for line in source_text.splitlines():
    if not re.match(r"^\| [A-Z]\d{2} \|", line):
        continue
    cells = [part.strip() for part in line.strip().strip("|").split("|")]
    require(len(cells) == 6, f"Incorrect source row: {line}")
    if len(cells) != 6:
        continue
    key, title, dated, kind, level, status = cells
    require(key not in registry, f"Duplicate key: {key}")
    require(bool(re.search(r"\]\(https?://[^)]+\)", title)), f"Missing title/URL: {key}")
    require(level in "ABCD" and len(level) == 1, f"Bad level: {key}")
    require(status in {"yes", "no"}, f"Bad read status: {key}")
    dates = re.findall(r"\d{4}-\d{2}-\d{2}", dated)
    require(bool(dates), f"No absolute date: {key}")
    for value in dates:
        try:
            require(date.fromisoformat(value) <= CUTOFF, f"Date beyond cutoff: {key}, {value}")
        except ValueError:
            errors.append(f"Invalid date: {key}, {value}")
    registry[key] = {"title": title, "level": level, "read": status}

ledgers = [json.loads(path.read_text(encoding="utf-8-sig")) for path in sorted((ROOT / "research").glob("RQ*-sources.json"))]
ledger = {source["key"]: source for entries in ledgers for source in entries}
require(set(ledger) == set(registry), "Source table and reading ledgers differ")
require(sum(map(len, ledgers)) == len(ledger), "Duplicate key in reading ledgers")
titles = [re.sub(r"\W+", "", source["title"]).lower() for source in ledger.values()]
require(len(set(titles)) == len(titles), "Duplicate work title: inspect source-count inflation")
for key, source in ledger.items():
    require(bool(source.get("read_scope")), f"Missing reading scope: {key}")
    if key in registry:
        require(source["level"] == registry[key]["level"] and source["read"] == registry[key]["read"], f"Registry mismatch: {key}")

all_cited = set()
for path in sorted((ROOT / "sota").glob("*.md")):
    content = path.read_text(encoding="utf-8-sig")
    cited = keys(content)
    all_cited |= cited
    require(bool(cited), f"No source citations: {path.name}")
    for key in cited:
        require(key in registry, f"Unknown key in {path.name}: {key}")
        if key in registry:
            require(registry[key]["read"] == "yes", f"Unread cited source: {path.name}, {key}")
    require("\ufffd" not in content, f"Encoding replacement character: {path.name}")
    require(not re.search(r"\b(?:TODO|FIXME|TBD)\b", content), f"Placeholder: {path.name}")

for question, importance in questions:
    content = read(f"sota/{question}.md")
    cited = keys(content)
    levels = Counter(registry[key]["level"] for key in cited if key in registry)
    if importance == "core":
        require(len(cited) >= 10, f"{question}: fewer than 10 cited sources")
        require(levels["A"] + levels["B"] > 0, f"{question}: missing A/B evidence")
    report.append(f"- {question} ({importance}): {len(cited)} cited read sources; " + ", ".join(f"{level}={levels[level]}" for level in "ABCD") + ".")

overview = read("sota/README.md")
hypotheses = re.findall(r"^(H\d+): (.+)$", overview, re.M)
require(bool(hypotheses), "No single-line hypotheses")
require([h for h, _ in hypotheses] == [f"H{i}" for i in range(1, len(hypotheses) + 1)], "Hypotheses not sequential")
for hypothesis, text in hypotheses:
    require(bool(keys(text)), f"Uncited hypothesis: {hypothesis}")
if hypotheses:
    require(overview.rstrip().splitlines()[-1].startswith(hypotheses[-1][0] + ":"), "Overview must end with hypotheses")

search_log = read("search-log.md")
for path in sorted((ROOT / "research").glob("RQ*-search-log.md")):
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if re.match(r"^\d{4}-\d{2}-\d{2}\s*\|", line):
            require(line in search_log, f"Missing logged search/retrieval from {path.name}: {line[:100]}")
require(set(registry) <= all_cited, "Retained but uncited sources: " + ", ".join(sorted(set(registry) - all_cited)))
expected = {"README.md", *(q + ".md" for q, _ in questions)}
require({p.name for p in (ROOT / "sota").glob("*.md")} == expected, "Unexpected or missing SOTA synthesis files")

output = ["# Validation report", "", "Validation date: 2026-11-13.", "", "Result: " + ("PASS" if not errors else "FAIL"), ""]
output += report
output += [f"- Source register: {len(registry)} distinct rows with valid date fields, levels, URLs and reading scopes.", f"- Hypotheses: {len(hypotheses)} sequential, single-line and source-cited; they end the cross-cutting synthesis.", "- All SOTA citation keys resolve to read sources; all retained sources are cited.", "- Every dated track search/retrieval entry is present in the consolidated log.", "", "These are local structural checks, not the user's unspecified external checker. They cannot establish factual entailment, completeness of web searching, or the truth of a source's claims. Manual citation/proposal review and independent primary-text spot checks are documented in decisions.md and audit notes."]
if errors:
    output += ["", "## Errors", "", *["- " + error for error in errors]]
(ROOT / "research" / "validation.md").write_text("\n".join(output) + "\n", encoding="utf-8")
print("\n".join(output))
raise SystemExit(1 if errors else 0)
