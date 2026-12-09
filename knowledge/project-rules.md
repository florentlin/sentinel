# Project rules and superseded decisions

Checked 2026-12-04 against the current Sentinel checkout. This is a guide to adopted records, not a new decision.

**Where to start:** [AGENTS.md](../AGENTS.md#maintenance) is the source of repository instructions. [CLAUDE.md](../CLAUDE.md) imports it rather than maintaining a second set of rules.

**When a convention changes:** Read the original decision and the newer decision together. Apply the newer decision to the provision it explicitly supersedes; do not assume it replaces the entire earlier record. Report an unresolved conflict rather than silently selecting a rule.

**Example:** [Decision 0004](../decisions/0004-english-everywhere.md#decision) supersedes item 2 of [Decision 0001](../decisions/0001-structure-and-conventions.md#decision). Repository documentation, AI rules, code, identifiers, and paths are in English. Decision 0004 leaves the other provisions of 0001 unchanged. Its [translation of existing notes](../decisions/0004-english-everywhere.md#consequences) is a documented migration exception, not a general repeal of the rule against rewriting snapshots.
