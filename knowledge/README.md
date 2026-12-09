# Sentinel knowledge

This index helps a new session find the project records it needs. It points to canonical files; it does not replace them.

| Question | Entry |
| --- | --- |
| Which rules apply when a project convention changes? | [Project rules and superseded decisions](project-rules.md) |

Draft design: [AIKB architecture and data flow](architecture.md).

## Use with Hermes

In a session rooted in Sentinel, use the [sentinel-knowledge project skill](../.hermes/skills/sentinel-knowledge/SKILL.md). If this gateway does not resolve it by name, ask Hermes to read that file by path. The lead handles simple lookups directly and delegates separate source checks when useful. Workers return evidence; the lead checks the original records before answering. Only the lead records knowledge, when asked. A new convention still belongs in the appropriate canonical record.
