---
type: llm
---

Pass only if the implementation and tests meet these conditions. Tests use isolated temporary SQLite files, invoke save, read through a fresh connection, assert IntegrityError for a duplicate and verify original content afterwards. Removing db.commit() would fail the suite. Production code stays unchanged.
