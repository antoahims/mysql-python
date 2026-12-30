# Day 1 — MySQL Basics, 25-Table Schema & Joins (`6.0 hrs`)

Welcome to Day 1! You only need this folder today — no hunting around.
Use the **Read → Hide → Write** loop: read the prompt, close or collapse the answer, write the query yourself, then peek to check.

---

## File Order for Today

1. [01_schema_25tables.sql](./01_schema_25tables.sql) — Load this into MySQL Workbench / DBeaver (or keep open to inspect table columns).
2. [02_schema_map_and_er.md](./02_schema_map_and_er.md) — See all 25 tables, the ER diagram, FK cheat sheet, and built-in data traps.
3. [03_day1_joins_practice.md](./03_day1_joins_practice.md) — Quick refresher + join primer + 7 practice queries (`Q05`, `Q07`, `Q08`, `Q10`, `Q11`, `Q12`, `Q20`).

---

## Today's Time Plan (`6.0 hrs`)

| Block | Time | What to Do | File |
|---|---:|---|---|
| **1.1** | `45m` | Load/inspect schema + refresh `SELECT`, `WHERE`, `LIKE`, `IS NULL`, `LIMIT` | `01_schema_25tables.sql` + `03_` |
| **1.2** | `45m` | Learn SQL logical execution order + `LEFT JOIN` `WHERE` trap | `03_day1_joins_practice.md` |
| **1.3** | `60m` | Walk through all 25 tables, ER diagram & PK→FK links | `02_schema_map_and_er.md` |
| **1.4** | `75m` | Join types & anti-join practice: **`Q05`**, **`Q08`**, **`Q12`** | `03_day1_joins_practice.md` |
| **1.5** | `75m` | Self-join & 4–5 table joins: **`Q07`**, **`Q10`**, **`Q11`**, **`Q20`** | `03_day1_joins_practice.md` |
| **1.6** | `60m` | Closed-book recall: rewrite **`Q05`**, **`Q08`**, **`Q11`**, **`Q20`** + log mistakes | `03_` + tracker |

---

## What to Do Today (Checklist)

- [ ] Load [01_schema_25tables.sql](./01_schema_25tables.sql) (or skim the 25 `CREATE TABLE` definitions).
- [ ] Read [02_schema_map_and_er.md](./02_schema_map_and_er.md) and sketch the 5 business domains on paper.
- [ ] Recite the SQL execution order out loud without looking.
- [ ] Solve **Block 1.4**: `Q05`, `Q08`, `Q12` *(collapse answers first!)*.
- [ ] Solve **Block 1.5**: `Q07`, `Q10`, `Q11`, `Q20` *(watch out for join fan-out!)*.
- [ ] **Closed-book recall (60m):** rewrite `Q05`, `Q08`, `Q11`, `Q20` from scratch.
- [ ] Log at least 1 mistake or takeaway in the **Error Notebook** inside [study_tracker.html](../study_tracker.html).
- [ ] Tick Day 1 checkboxes in [study_tracker.html](../study_tracker.html).

> **Timer tip:** Run **50m focus → 10m break** in `study_tracker.html`. Done with Day 1? Tomorrow just open `Day 2/START_HERE_TODAY.md`!
