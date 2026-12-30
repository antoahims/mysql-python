# Day 4 — Window Functions, Dates, Strings & Business Queries (`6.0 hrs`)

> **Today's win:** Master `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`/`LEAD`, running totals, and MySQL date/string functions — the exact queries that separate average candidates from strong hires.

---

## Files in Order

1. **[01_window_and_functions_guide.md](./01_window_and_functions_guide.md)** — Crisp reference for ranking windows, `LAG`/`LEAD`, running totals, `ROWS` vs `RANGE`, and MySQL date/string helpers.
2. **[02_day4_queries_practice.md](./02_day4_queries_practice.md)** — 7 high-signal queries (`Q21`, `Q22`, `Q25`, `Q27`, `Q28`, `Q29`, `Q30`) with collapsible answers + out-loud verbal drill prompts.

*(Need your DB loaded? Schema lives in [../Day 1/01_schema_25tables.sql](../Day%201/01_schema_25tables.sql).)*

---

## Time Blocks (`6.0 hrs` / `360 min`)

| Block | Time | Duration | What to Do |
|---|---|---:|---|
| **4.1** | `0:00–1:15` | `75m` | Read ranking windows (`01_`), then solve `Q25` & `Q29` (`02_`). |
| **4.2** | `1:15–2:30` | `75m` | Read frames, running totals & `LAG`/`LEAD` (`01_`), then solve `Q27` & `Q28` (`02_`). |
| **4.3** | `2:30–3:30` | `60m` | Read date & string functions + SARGable tip (`01_`), then solve `Q30` (`02_`). |
| **4.4** | `3:30–4:45` | `75m` | Solve business queries `Q21` & `Q22` (`02_`) — watch join/refund grain! |
| **4.5** | `4:45–5:30` | `45m` | **Out-loud verbal drill:** explain `Q25`, `Q27`, `Q28`, `Q29`, `Q30` in 2 min each (grain → trap → window vs `GROUP BY`). |
| **4.6** | `5:30–6:00` | `30m` | **Closed-book mini-drill:** rewrite `Q25` & `Q28` from a blank editor, then log mistakes in Error Notebook. |

---

## What to Do Today (Checklist)

- [ ] Read **01_window_and_functions_guide.md** (ranking tie table + `ROWS` vs `RANGE` + `LAG`/`NULLIF` + date/string helpers).
- [ ] Practice **`Q25`** (Top 3 products/category) — explain `DENSE_RANK()` vs `ROW_NUMBER()`.
- [ ] Practice **`Q29`** (2nd most recent order/customer) — tie-break with `order_id DESC`.
- [ ] Practice **`Q27`** (Running cumulative revenue) — include explicit `ROWS BETWEEN` frame.
- [ ] Practice **`Q28`** (MoM growth `LAG()`) — protect divide-by-zero with `NULLIF`.
- [ ] Practice **`Q30`** (Days gap between orders) — handle first order `NULL` cleanly.
- [ ] Practice **`Q21`** (Most-returned products & refunds) and **`Q22`** (Suppliers > 50k).
- [ ] Finish 45m **out-loud verbal explanation drill** (pretend an interviewer is listening).
- [ ] Rewrite **`Q25`** and **`Q28`** closed-book with zero peeking.
- [ ] Update progress & 1-line Error Notebook in [../study_tracker.html](../study_tracker.html).

> **Done for today?** Tomorrow is **Day 5** — the final MySQL day (remaining tables, theory cheatsheet & 75-min SQL mock)!
