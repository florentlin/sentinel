# Size of a Hermes Kanban handoff

Source inspected 2026-12-01. The [worker brief renderer](https://github.com/NousResearch/hermes-agent/blob/bf0203a794a07aac3ff764972ab9087baa4e4f4e/hermes_cli/kanban_db_context.py) clips individual fields by Python character count. The [launch path](https://github.com/NousResearch/hermes-agent/blob/bf0203a794a07aac3ff764972ab9087baa4e4f4e/gateway/session_kanban.py#L351-L357) adds preloaded skills and the task instruction around that brief. The full model input also includes the system prompt and tool descriptions.

The following illustration uses Hermes revision `bf0203a794a07aac3ff764972ab9087baa4e4f4e`, its SQLite schema and tiktoken 0.14.0. It renders a synthetic card in memory. Measured counts cover only the rendered brief, including its Markdown headings and line breaks.

| Card content | Characters | Tokens (o200k_base) |
|---|---:|---:|
| One-sentence body | 184 | 50 |
| Same body and one dated comment | 363 | 95 |

```python
import sqlite3
from unittest.mock import patch

import tiktoken
from hermes_cli import kanban_db as kb

card = "t_a1b2c3d4"
now = 1796126400
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript(kb.SCHEMA_SQL)
db.execute(
    "INSERT INTO tasks (id, title, body, assignee, status, created_at) "
    "VALUES (?, ?, ?, ?, ?, ?)",
    (card, "Update the paper", "Revise the abstract to reflect the current research question.",
     "editor", "running", 1),
)
encoding = tiktoken.get_encoding("o200k_base")


def size():
    with patch("time.time", return_value=now):
        brief = kb.build_worker_context(db, card)
    return len(brief), len(encoding.encode(brief))


assert size() == (184, 50)
db.execute(
    "INSERT INTO task_comments (task_id, author, body, created_at) VALUES (?, ?, ?, ?)",
    (card, "owner", "The owner approved a single manuscript. Use the framing paper "
     "and keep the glossary in the appendix.", now),
)
assert size() == (363, 95)
```

The body can contribute 8,192 characters and the 30 most recent comments can contribute 2,048 characters each. Together they can supply 69,632 characters before headers, truncation notices, prior runs, dependency handoffs and attachment paths. The implementation sets no overall token ceiling on this rendering. A project-level estimate would require the distribution of actual card contents and the executor's tokenizer.
