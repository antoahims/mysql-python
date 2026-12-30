# Day 2 — Aggregates, `GROUP BY`, `HAVING` & Core `Q02`/`Q03`/`Q06` (`6.0 hrs`)

Welcome to Day 2! Today locks in the most common SQL interview trap: **grouping, `WHERE` vs `HAVING`, duplicate detection, and the famous `Q06` nuance (`> 5000`)**.

---

## File Order for Today

1. [01_group_by_and_having_guide.md](./01_group_by_and_having_guide.md) — Aggregates, `ONLY_FULL_GROUP_BY`, `WHERE` vs `HAVING`, `CASE WHEN`, and the `Q06` A/B/C comparison.
2. [02_day2_queries_practice.md](./02_day2_queries_practice.md) — Hands-on practice with collapsible answers (`Q02`, `Q03`, `Q06`, `Q09`, `Q12`, `Q13`).
3. [03_paper_drill.md](./03_paper_drill.md) — 3 closed-book pen-and-paper interview prompts + collapsible answer check.

*(Need to peek at table/column names? Open `../Day 1/02_schema_map_and_er.md`.)*

---

## Today's Time Plan (`6.0 hrs`)

| Block | Time | What to Do | File |
|---|---:|---|---|
| **2.1** | `45m` | Aggregates (`COUNT*` vs `COUNT(col)` vs `DISTINCT`) & `ONLY_FULL_GROUP_BY` | `01_group_by_and_having_guide.md` |
| **2.2** | `45m` | `WHERE` vs `HAVING` drill (pre- vs post-aggregation filtering) | `01_group_by_and_having_guide.md` |
| **2.3** | `60m` | Duplicates & top order count: **`Q02`**, **`Q03`** (tie-safe!) | `02_day2_queries_practice.md` |
| **2.4** | `60m` | Master **`Q06` nuance** (`> 5000`): Variant A vs B vs C | `01_` + `02_day2_queries_practice.md` |
| **2.5** | `75m` | Conditional `CASE WHEN` + totals/underpaid: **`Q09`**, **`Q12`**, **`Q13`** *(plus quick check on `Q07`/`Q10`)* | `02_day2_queries_practice.md` |
| **2.6** | `75m` | Pen-and-paper closed-book drill + log mistakes | `03_paper_drill.md` + tracker |

---

## What to Do Today (Checklist)

- [ ] Explain out loud why `COUNT(*)` differs from `COUNT(col)` and why `AVG` ignores `NULL`.
- [ ] Read `WHERE` vs `HAVING` in [01_group_by_and_having_guide.md](./01_group_by_and_having_guide.md).
- [ ] Solve **`Q02`** (find dups + full rows + safe MySQL `DELETE`) and **`Q03`** (`LIMIT 1` vs tie-safe `DENSE_RANK()`).
- [ ] Write **all 3 variants (A, B, C)** of **`Q06`** (`> 5000`) and practice the 10-second clarifying question.
- [ ] Solve **`Q09`**, **`Q12`**, and **`Q13`** (underpaid orders using `SUM(CASE WHEN ...)`).
- [ ] Complete [03_paper_drill.md](./03_paper_drill.md) **without autocomplete**, then check your answers.
- [ ] Log today's slips in [study_tracker.html](../study_tracker.html) → **Error Notebook** & tick Day 2 boxes.

> Tomorrow: open `Day 3/START_HERE_TODAY.md` for subqueries, the `NOT IN` NULL trap, CTEs, and the **30-min Core 6 Speed Test**!
