# MySQL (75%) & Python (25%) — 7-Day Full-Time Interview Prep Timetable + Maintenance Plan

> **Sprint Goal:** Finish **100% of MySQL first (Days 1–5)**, refresh and complete **all 44 Python programs strictly in official curriculum order (Days 6–7)**, submit applications on **Day 7**, and stay interview-sharp with the **Days 8–10+ repeating maintenance cycle** until your interview date is scheduled.

---

## 1. Sprint Profile & Exact Allocation

| Parameter | Plan |
|---|---|
| **Exam Split Target** | **75% MySQL / 25% Python** |
| **Execution Sequence** | **ALL MySQL first (Days 1–5)** → **ALL Python + Integrated Mock (Days 6–7)** |
| **Application Timeline** | Applying in **1 week** (end of Day 7); interview date unknown |
| **Daily Capacity** | **5.0–6.0 hrs/day** (full-time sprint) |
| **Starting Baseline** | Knows MySQL basics · Learned Python basics 1 yr ago & forgot (needs fast refresher first) |
| **SQL Scope** | **25-table e-commerce schema** (14 named + 11 companion tables) · **32 solved queries (`Q01`–`Q32`)** · Theory cheatsheet |
| **Python Scope** | **Official curriculum order** (NOT photo batch order) · **9 Priority (`*`)** + Batch 1 (18) + Batch 2 (17) + Batch 3 (16) = **44 programs (`P01`–`P44`)** |
| **7-Day Sprint Total** | **40.0 hrs** = **29.5 hrs MySQL (73.75%)** + **10.5 hrs Python (26.25%)** *(see Day 7 note below)* |

> **Effective 75/25 Split Note:** By day allocation, Days 1–5 = **29.5 hrs MySQL (73.75%)** and Days 6–7 = **10.5 hrs Python + Mock (26.25%)**. Because Day 7 includes the **90-min Final Integrated Mock (60m SQL / 20m Python / 10m review)**, actual study time inside the 40.0 hrs is **30.5 hrs SQL (76.25%)**, **9.33 hrs Python (23.33%)**, and **0.17 hrs review (0.42%)** — dead-on the 75/25 target.

### 7-Day Overview Table

| Day | Phase | Primary Focus | Hours | % of 40.0h | Key IDs Covered |
|---|---|---|---:|---:|---|
| **Day 1** | MySQL | Basics refresher, execution order, 25-table schema, all joins, 4–5 table joins, closed-book recall | **6.0** | **15.00%** | `Q05`, `Q07`, `Q08`, `Q10`, `Q11`, `Q12`, `Q20` |
| **Day 2** | MySQL | Aggregates, `GROUP BY` / `ONLY_FULL_GROUP_BY`, `WHERE` vs `HAVING`, `Q06` nuance, duplicates, `CASE WHEN`, paper drill | **6.0** | **15.00%** | `Q02`, `Q03`, `Q06`, `Q07`, `Q09`, `Q10`, `Q12`, `Q13` |
| **Day 3** | MySQL | Subqueries, `NOT IN` NULL trap, `EXISTS`/`NOT EXISTS`, Core 6 mastery, CTEs, `UNION`, NULL helpers, 30m speed test | **6.0** | **15.00%** | `Q01`–`Q06`, `Q23`, `Q24`, `Q26`, `Q31`, `Q32` |
| **Day 4** | MySQL | Window functions, `LAG`/`LEAD`, running totals, date/string fns, returns/inventory/suppliers/coupons, verbal drill | **6.0** | **15.00%** | `Q19`, `Q21`–`Q25`, `Q27`–`Q30`, `Q32` |
| **Day 5** | MySQL | Remaining 25-table domains, theory/indexing/normalization/ACID, 75m SQL mock, review & Python env setup | **5.5** | **13.75%** | `Q14`–`Q18` + full `Q01`–`Q32` mock/audit |
| **Day 6** | Python | Module 0 Refresher → Mod 1 (`P01`) → Mod 2 (`P02`) → Mod 3 (`P03`–`P05`) → Mod 4A (`P06`–`P12`) → Mod 4B (`P13`–`P23`) | **5.5** | **13.75%** | `P01`–`P23` (7 of 9 Priority `*` items) |
| **Day 7** | Python + Mock | Mod 5 Lists (`P24`–`P36`) → Mod 6 Dicts/Sets (`P37`–`P39`) → Mod 7 Fns/Recursion (`P40`–`P44`) → Final Mock → Apply | **5.0** | **12.50%** | `P24`–`P44` (2 of 9 Priority `*` items) + Integrated Mock |
| **MySQL Total (Days 1–5)** | | | **29.5** | **73.75%** | All `Q01`–`Q32` + Section D Theory |
| **Python + Mock Total (Days 6–7)** | | | **10.5** | **26.25%** | All `P01`–`P44` + Final Mock |
| **Grand Total** | | | **40.0** | **100.00%** | **76 Master Topics (`32 SQL + 44 Python`)** |

```mermaid
xychart-beta
    title "7-Day Full-Time Sprint Hours (Total = 40.0 hrs)"
    x-axis ["Day 1 (SQL)", "Day 2 (SQL)", "Day 3 (SQL)", "Day 4 (SQL)", "Day 5 (SQL)", "Day 6 (Py)", "Day 7 (Py+Mock)"]
    y-axis "Hours" 0 --> 7
    bar [6.0, 6.0, 6.0, 6.0, 5.5, 5.5, 5.0]
```

---

## 2. Companion Files (Open Side-by-Side)

| File | Purpose | When to Use |
|---|---|---|
| [schema_25tables.sql](file:///home/anto/Documents/mysql%20python/schema_25tables.sql) | Pure runnable MySQL 8.0 DDL + seed `INSERT`s for all 25 tables | Day 1 setup + Days 1–5 query verification |
| [mysql_25table_schema_and_qa.md](file:///home/anto/Documents/mysql%20python/mysql_25table_schema_and_qa.md) | Schema guide, Mermaid ER diagram, `Q01`–`Q32` solutions & edge cases, Section D theory cheatsheet | Days 1–5 primary reference + Day 8/10 review |
| [python_solved_official_order.md](file:///home/anto/Documents/mysql%20python/python_solved_official_order.md) | Module 0 refresher, traceability matrix, `P01`–`P44` manual + Pythonic solutions & complexity | Days 6–7 primary reference + Day 9/10 review |
| [python_44_programs.py](file:///home/anto/Documents/mysql%20python/python_44_programs.py) | Runnable Python 3 file with all 44 functions + `assert` self-test suite | Day 5 sanity check + Days 6–7 coding/testing |
| [study_tracker.html](file:///home/anto/Documents/mysql%20python/study_tracker.html) | Offline interactive tracker (progress bars, focus timer, topic filters, Error Notebook) | Every single day alongside your editor |

---

## 3. Daily Operating Loop: **Read → Hide → Write**

Use this loop on **every** query (`Q01`–`Q32`) and **every** program (`P01`–`P44`). Passive reading creates false confidence; interviews test blank-editor recall.

```mermaid
flowchart LR
    A["1. Read (25% time)<br/>Understand grain, trap, or manual logic"] --> B["2. Hide (5 sec)<br/>Close markdown / turn paper over"]
    B --> C["3. Write (55% time)<br/>Code from blank editor or paper + test edge cases"]
    C --> D["4. Verify & Log (20% time)<br/>Compare output, log 1-line rule if wrong"]
    D -->|Missed or >8 min| B
```

- **Timer Rhythm:** Use the built-in tracker timer: **50m deep focus → 10m break** (or **25m Pomodoro → 5m break** when fatigued).
- **No-Autocomplete Rule:** On drill blocks, disable Copilot/AI suggestions and write SQL/Python raw.
- **Edge-Case Habit:** Before declaring a solution "done," mentally test:
  - **SQL:** `NULL` values, ties in rankings, duplicate rows, zero-row results (empty set), `0` denominator.
  - **Python:** empty input `""`/`[]`, single element, duplicates/ties, negatives, `0`/`1`, mixed case, extra spaces, punctuation.

---

## 4. Hour-by-Hour 7-Day Timetable

*(Recommended daily window: start at 09:00 with a 50/10 break cadence plus one 30–45 min meal break. Times below are net **study minutes**.)*

### Day 1 — MySQL: Refresher, Schema & All Joins (`6.0 hrs` / `360 min` · `15.00%`)

| Time Block | Duration | Topic & Concrete Tasks | IDs | Exit Criterion |
|---|---:|---|---|---|
| **1.1** `0:00–0:45` | `45m (0.75h)` | **SQL Environment + Basics Refresher:** Load `schema_25tables.sql` (or inspect DDL). Review `SELECT`, `DISTINCT`, `WHERE`, `AND/OR/NOT`, `BETWEEN`, `IN`, `LIKE`, `IS NULL`, `ORDER BY`, `LIMIT/OFFSET`. | — | Can write 5 quick filter queries without syntax lookup |
| **1.2** `0:45–1:30` | `45m (0.75h)` | **Logical SQL Execution Order:** Memorize `FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`. Understand why `SELECT` aliases fail in `WHERE` and why `WHERE` filters before `LEFT JOIN` traps turn outer joins into inner joins. | — | Can recite order + explain the `LEFT JOIN` `WHERE` trap in 60s |
| **1.3** `1:30–2:30` | `60m (1.00h)` | **25-Table Schema Mapping:** Read the ER diagram in `mysql_25table_schema_and_qa.md`. Map PK→FK chains across all 14 user-named tables (`CUSTOMERS`, `ORDERS`, `ORDERPROMOTION`, `ORDERDETAILS`, `PROMOTIONS`, `PRODUCTS`, `PAYMENTS`, `CART`, `CARTITEMS`, `REVIEW`, `WISHLIST`, `SHIPPERS`, `EMPLOYEES`, `CATEGORIES`) and 11 companion tables (`DEPARTMENTS`, `ADDRESSES`, `SUPPLIERS`, `WAREHOUSES`, `INVENTORY`, `SHIPMENTS`, `RETURNS`, `REFUNDS`, `COUPONS`, `CUSTOMERCOUPONS`, `AUDITLOGS`). | — | Sketch all 5 business domains & core FK links on 1 sheet |
| **1.4** `2:30–3:45` | `75m (1.25h)` | **Join Types & Anti-Join Pattern:** Practice `INNER`, `LEFT`, `RIGHT`, `CROSS`, and MySQL `FULL OUTER JOIN` emulation (`LEFT UNION RIGHT`). Master `LEFT JOIN ... WHERE right.pk IS NULL`. | `Q05`, `Q08`, `Q12` | All 3 solved cleanly; `Q05` & `Q08` verified against non-ordering customers/products |
| **1.5** `3:45–5:00` | `75m (1.25h)` | **Self-Join & 4–5 Table Joins:** Trace join grain to prevent row-multiplication (fan-out) bugs when joining `ORDERDETAILS` + `PAYMENTS` + `ADDRESSES`. Solve employee-manager self-join, 5-table invoice, category revenue, and city AOV. | `Q07`, `Q10`, `Q11`, `Q20` | Explain the output grain of every join; 0 duplicated totals |
| **1.6** `5:00–6:00` | `60m (1.00h)` | **Closed-Book Recall + Error Notebook:** Hide notes. Rewrite schema join paths plus `Q05`, `Q08`, `Q11`, `Q20` from scratch. Log every missed FK or join-condition mistake. | `Q05`, `Q08`, `Q11`, `Q20` | ≥ 3/4 correct on first cold pass; errors logged |

**Day 1 Check:** `0.75 + 0.75 + 1.00 + 1.25 + 1.25 + 1.00 = 6.00 hrs`

---

### Day 2 — MySQL: Aggregates, `GROUP BY`, `HAVING`, `Q06` Nuance & `CASE WHEN` (`6.0 hrs` / `360 min` · `15.00%`)

| Time Block | Duration | Topic & Concrete Tasks | IDs | Exit Criterion |
|---|---:|---|---|---|
| **2.1** `0:00–0:45` | `45m (0.75h)` | **Aggregates & `ONLY_FULL_GROUP_BY`:** Master `COUNT(*)` vs `COUNT(col)` vs `COUNT(DISTINCT col)`, `SUM`, `AVG` (ignores `NULL`!), `MIN`, `MAX`. Practice writing queries compliant with MySQL 8's `ONLY_FULL_GROUP_BY` mode. | — | Explain `COUNT(*)` vs `COUNT(col)` & fix an invalid `GROUP BY` |
| **2.2** `0:45–1:30` | `45m (0.75h)` | **`WHERE` vs `HAVING` Drill:** Compare pre-aggregation vs post-aggregation filtering, aggregate restrictions, and performance (filter early in `WHERE`, keep aggregate predicates in `HAVING`). | — | Convert 3 buggy `WHERE SUM(...)` queries cleanly |
| **2.3** `1:30–2:30` | `60m (1.00h)` | **Duplicates & Top Order Count:** Solve duplicate emails (`GROUP BY ... HAVING COUNT(*) > 1`, fetch full duplicate rows, safe deduplication `DELETE`). Solve customer with largest # of orders (`LIMIT 1` vs tie-safe `DENSE_RANK()` / `HAVING COUNT(*) = MAX`). | `Q02`, `Q03` | Handle email duplicates + tied max order counts cleanly |
| **2.4** `2:30–3:30` | `60m (1.00h)` | **`Q06` Interview Nuance Mastery (`> 5000`):** Contrast all 3 readings of *"customer order greater than 5000 name"*: **(A)** `HAVING SUM(...) > 5000` (all customers >5k total), **(B)** `HAVING SUM(...) > 5000 ORDER BY total_spent DESC LIMIT 1` (single highest spender >5k), **(C)** `WHERE total_amount > 5000` (single order >5k). Practice the exact clarifying question to ask interviewers. | `Q06` | Write A, B, and C from memory & state when each applies |
| **2.5** `3:30–4:45` | `75m (1.25h)` | **Conditional Aggregation (`CASE WHEN`) + Multi-Table Totals:** Build pivot-style status counts with `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`. Re-solve & verify revenue/AOV/payment queries including underpaid orders. | `Q07`, `Q09`, `Q10`, `Q12`, `Q13` | `Q09` compares qty vs revenue; `Q13` isolates underpaid orders |
| **2.6** `4:45–6:00` | `75m (1.25h)` | **Pen-and-Paper Drill + Audit:** Hand-write `Q02`, `Q03`, `Q06` (A/B/C), `Q09`, `Q12`, `Q13` with zero autocomplete. Type into SQL to verify, then log bugs in Error Notebook. | `Q02`, `Q03`, `Q06`, `Q09`, `Q12`, `Q13` | Zero syntax typos on paper-to-editor transfer |

**Day 2 Check:** `0.75 + 0.75 + 1.00 + 1.00 + 1.25 + 1.25 = 6.00 hrs`

---

### Day 3 — MySQL: Subqueries, `NOT IN` Trap, Core 6 Mastery, CTEs & Speed Test (`6.0 hrs` / `360 min` · `15.00%`)

| Time Block | Duration | Topic & Concrete Tasks | IDs | Exit Criterion |
|---|---:|---|---|---|
| **3.1** `0:00–1:00` | `60m (1.00h)` | **Subqueries & The `NOT IN` NULL Trap:** Scalar, multi-row, derived-table, and correlated subqueries. Prove why **one `NULL`** inside `NOT IN (...)` returns **0 rows**; fix with `IS NOT NULL` or prefer `NOT EXISTS`. Re-solve `Q05` via all 3 methods (`LEFT JOIN ... IS NULL`, `NOT EXISTS`, safe `NOT IN`). | `Q05` | Explain the NULL trap in 30s + write all 3 `Q05` methods |
| **3.2** `1:00–2:15` | `75m (1.25h)` | **Core 6 Multi-Method Mastery (`Q01`, `Q04`):** `Q01` 2nd highest salary via (1) `< (SELECT MAX(...))`, (2) `DISTINCT ... LIMIT 1 OFFSET 1` wrapped in `IFNULL(...)` to return `NULL` if missing, (3) `DENSE_RANK()`. `Q04` dept highest salary via (1) multi-column `(dept_id, salary) IN`, (2) correlated subquery, (3) `DENSE_RANK() PARTITION BY`. | `Q01`, `Q04` | All 3 methods for `Q01` and ≥ 2 methods for `Q04` working with ties |
| **3.3** `2:15–3:30` | `75m (1.25h)` | **CTEs (`WITH`) & Relational Division:** Break multi-step logic into readable named CTEs. Solve spend > avg customer spend, employees > dept avg salary (correlated vs CTE+join), coupon + above-AOV customers, and relational division (customers who bought from **every** category). | `Q23`, `Q24`, `Q26`, `Q32` | `Q24` solved via `COUNT(DISTINCT)` + double `NOT EXISTS` note |
| **3.4** `3:30–4:30` | `60m (1.00h)` | **Set Ops & `NULL` Helpers:** `UNION` (dedup/sort) vs `UNION ALL` (faster, preserves dupes), simulating `INTERSECT`/`EXCEPT` in MySQL, `COALESCE`, `IFNULL`, and `NULLIF` (divide-by-zero shield). Solve customers who bought in 2025 but NOT 2026 (`Q31`). | `Q31` | Solve `Q31` 2 ways (`NOT EXISTS` + conditional `HAVING`) |
| **3.5** `4:30–5:00` | `30m (0.50h)` | **⏱️ 30-Min Core 6 Speed Test:** Closed-book, blank editor. Write `Q01`, `Q02`, `Q03`, `Q04`, `Q05`, and `Q06` (state nuance A/B/C) strictly in 30 minutes (5 min/query cap). | `Q01`–`Q06` | All 6 completed inside 30:00 |
| **3.6** `5:00–6:00` | `60m (1.00h)` | **Speed Test Grading & Repair:** Test ties, `NULL`s, duplicates, and empty-set cases. Re-write any slow or flawed query from scratch. Update Error Notebook. | `Q01`–`Q06` | 6/6 Core queries interview-solid |

**Day 3 Check:** `1.00 + 1.25 + 1.25 + 1.00 + 0.50 + 1.00 = 6.00 hrs`

---

### Day 4 — MySQL: Window Functions, Dates/Strings, Ops Queries & Verbal Drill (`6.0 hrs` / `360 min` · `15.00%`)

| Time Block | Duration | Topic & Concrete Tasks | IDs | Exit Criterion |
|---|---:|---|---|---|
| **4.1** `0:00–1:15` | `75m (1.25h)` | **Ranking Windows (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `NTILE`):** Master `PARTITION BY` + `ORDER BY`, tie behavior (`1,2,3,4` vs `1,1,3,4` vs `1,1,2,3`), and why window functions cannot go directly inside `WHERE` (wrap in CTE/subquery). Solve top-3 products/category and 2nd most recent order/customer. | `Q25`, `Q29` | Pick the exact right ranking function for ties vs strict top-N |
| **4.2** `1:15–2:30` | `75m (1.25h)` | **Frames, Running Totals, `LAG()` & `LEAD()`:** Practice `SUM(...) OVER (ORDER BY ... ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` vs `RANGE` duplicate-date trap. Solve running cumulative revenue and MoM revenue growth using `LAG()` + `NULLIF(..., 0)`. | `Q27`, `Q28` | Correctly handle first-month `NULL` & zero prior-month revenue |
| **4.3** `2:30–3:30` | `60m (1.00h)` | **Date & String Functions:** Review `DATEDIFF`, `TIMESTAMPDIFF`, `DATE_FORMAT`, `DATE_ADD`/`DATE_SUB`, `YEAR`/`MONTH`, `CONCAT`, `SUBSTRING`, `TRIM`, `LOWER`/`UPPER`, `REPLACE`. Note **sargable** date filters (`>= '2025-01-01' AND < '2026-01-01'` beats `YEAR(col) = 2025` for indexes). Solve order-gap days query. | `Q30` | `Q30` handles each customer's first order (`NULL` gap) cleanly |
| **4.4** `3:30–4:45` | `75m (1.25h)` | **Returns, Inventory, Suppliers & Coupons Queries:** Practice real-world multi-table analytics: low stock across warehouses (`INVENTORY` + `WAREHOUSES`), most-returned products & refunds (`RETURNS` + `REFUNDS`), suppliers > 50k (`SUPPLIERS`), and revisit coupon + above-AOV (`COUPONS` + `CUSTOMERCOUPONS`). | `Q19`, `Q21`, `Q22`, `Q23` | Verify aggregation grain (no double-counting refunds or order details) |
| **4.5** `4:45–5:30` | `45m (0.75h)` | **Verbal Explanation Drill:** Speak aloud for 2 min per query covering: *(1) grain, (2) trap avoided, (3) why window vs `GROUP BY`, (4) index hint*. | `Q24`, `Q25`, `Q27`, `Q28`, `Q29`, `Q30`, `Q32` | Clear, calm, concise explanation on all 7 queries |
| **4.6** `5:30–6:00` | `30m (0.50h)` | **Closed-Book Mini-Drill:** Rewrite `Q25` and `Q28` from blank screen. Log frame/partition/NULL slips in Error Notebook. | `Q25`, `Q28` | Both pass first attempt without peeking |

**Day 4 Check:** `1.25 + 1.25 + 1.00 + 1.25 + 0.75 + 0.50 = 6.00 hrs`

---

### Day 5 — MySQL: Remaining Tables, Theory, 75-Min Mock & Python Prep (`5.5 hrs` / `330 min` · `13.75%`)

| Time Block | Duration | Topic & Concrete Tasks | IDs | Exit Criterion |
|---|---:|---|---|---|
| **5.1** `0:00–1:15` | `75m (1.25h)` | **Remaining 25-Table Domains:** Cover `CART`, `CARTITEMS`, `WISHLIST`, `REVIEW`, `PROMOTIONS`, `ORDERPROMOTION`, `SHIPPERS`, `SHIPMENTS`, plus brief `AUDITLOGS` usage note. Solve promo discount/revenue, abandoned cart value, wishlisted-not-bought, top-rated ≥3 reviews, and shipper late deliveries. | `Q14`, `Q15`, `Q16`, `Q17`, `Q18` | Every single one of the 25 tables touched at least once across Days 1–5 |
| **5.2** `1:15–2:30` | `75m (1.25h)` | **MySQL Theory Cheatsheet (Section D):** Master SQL execution order, `WHERE` vs `HAVING`, `RANK`/`DENSE_RANK`/`ROW_NUMBER`, `DELETE` vs `TRUNCATE` vs `DROP`, `UNION` vs `UNION ALL`, `CHAR` vs `VARCHAR`, B-Tree **leftmost prefix index rule**, `EXPLAIN` (`type`, `key`, `rows`, `Extra`), **1NF–3NF** normalization, and **ACID** properties. | Theory | Answer 10 rapid-fire theory questions aloud in < 60s each |
| **5.3** `2:30–3:45` | `75m (1.25h)` | **⏱️ 75-Min Timed SQL Mock Exam:** Closed-book, no AI. Solve 10 queries covering every tier: 1 ranking (`Q01`/`Q04`), 1 dup/count (`Q02`/`Q03`), 1 anti-join (`Q05`/`Q16`), 1 `Q06` nuance, 1 self-join (`Q11`), 1 revenue/promo/underpaid (`Q13`/`Q14`), 1 late/return (`Q18`/`Q21`), 1 division (`Q24`), 1 top-N window (`Q25`/`Q29`), 1 MoM/gap (`Q28`/`Q30`) + 3 theory Qs. | Mock (`Q01`–`Q32`) | Complete all 10 queries + 3 theory prompts inside 75:00 |
| **5.4** `3:45–4:45` | `60m (1.00h)` | **Mock Grading & Weak-Query Repair:** Check every line against `mysql_25table_schema_and_qa.md`. Re-write any query that exceeded 8 min or had a bug. Update Error Notebook. | Mock Review | Target ≥ 8/10 clean queries; weak spots flagged |
| **5.5** `4:45–5:15` | `30m (0.50h)` | **Full `Q01`–`Q32` Audit:** Skim checklist in `study_tracker.html`; confirm all 32 queries checked off and tag your Top 5 hardest SQL queries for Days 8–10 maintenance. | `Q01`–`Q32` | 32/32 SQL queries accounted for |
| **5.6** `5:15–5:30` | `15m (0.25h)` | **Python Environment Setup:** Check `python3 --version`, open `python_44_programs.py` and `python_solved_official_order.md`, run `python3 python_44_programs.py` once to confirm a green test run for Day 6. ***(MySQL Phase Complete!)*** | — | Zero errors running self-test script |

**Day 5 Check:** `1.25 + 1.25 + 1.25 + 1.00 + 0.50 + 0.25 = 5.50 hrs`

---

### Day 6 — Python: Fast 1-Year-Gap Refresher + Modules 1–4 (`P01`–`P23`) (`5.5 hrs` / `330 min` · `13.75%`)

> **Order Rule:** Strictly **official Python curriculum order** (NOT photo batch order). Priority items are marked **`*`**. Write **manual interview logic first**, then inspect the Pythonic shortcut.

| Time Block | Duration | Module & Concrete Programs | IDs | Exit Criterion |
|---|---:|---|---|---|
| **6.1** `0:00–1:00` | `60m (1.00h)` | **Module 0 — Fast 1-Year-Gap Syntax Refresher:** Variables/types, f-strings, `if/elif/else`, `for`/`while`, `range(start, stop, step)`, slicing (`[::-1]`), `list`/`dict`/`set` idioms, `ord()`/`chr()` ASCII (`'A'=65`, `'a'=97`, diff `32`), comprehensions, functions, recursion base cases, common gotchas (`//` vs `/`, mutable defaults). | Mod 0 | Write a tiny loop + dict count + slice snippet without lookup |
| **6.2** `1:00–1:30` | `30m (0.50h)` | **Module 1 — Variables & Swapping** (`P01`: swap 2 nums — temp var, arithmetic, tuple unpacking) + **Module 2 — Conditionals** (`P02`: greatest of 3 **`*`** — `if/elif/else` handling ties + `max()`). | `P01`, `P02*` | Both pass tie & negative test cases |
| **6.3** `1:30–2:15` | `45m (0.75h)` | **Module 3 — Loops & Math:** `P03` prime check (loop to `√n`, guard `<=1` and `2`), `P04` factorial loop (`0! = 1`, negative guard), `P05` Fibonacci loop (`n = 0, 1, 2`). | `P03`–`P05` | All 3 written without recursion + edge cases tested |
| **6.4** `2:15–3:30` | `75m (1.25h)` | **Module 4A — Strings Core:** `P06` string length w/o `len()`, `P07` reverse string **`*`** (manual loop vs `[::-1]`), `P08` palindrome, `P09` remove spaces **`*`**, `P10` upper/lower **`*`**, `P11` capital → small via ASCII `ord`/`chr` **`*`**, `P12` capitalize first letter. | `P06`–`P12` | Explain `ord('A')=65`, `ord('a')=97`, `+32` shift without peeking |
| **6.5** `3:30–5:00` | `90m (1.50h)` | **Module 4B — Strings Counts & Checks:** `P13` count vowels **`*`**, `P14` count consonants, `P15` count words **`*`** (multi-space & trim edge case!), `P16` count chars, `P17` count upper/lower, `P18` char exists, `P19` count occurrence, `P20` replace word, `P21` only alphabets, `P22` check special chars, `P23` longest word. | `P13`–`P23` | `P15` passes `"  hi   there  " → 2`; `P14` skips digits/spaces |
| **6.6** `5:00–5:30` | `30m (0.50h)` | **Closed-Book Priority Sprint:** Hide notes. Rewrite all **7 Day-6 Priority items** (`P02*`, `P07*`, `P09*`, `P10*`, `P11*`, `P13*`, `P15*`) from blank editor. Log mistakes in Error Notebook. | `P02*`, `P07*`, `P09*`, `P10*`, `P11*`, `P13*`, `P15*` | ≥ 6/7 bug-free on cold run |

**Day 6 Check:** `1.00 + 0.50 + 0.75 + 1.25 + 1.50 + 0.50 = 5.50 hrs`

---

### Day 7 — Python Modules 5–7 (`P24`–`P44`), Final Integrated Mock & Apply (`5.0 hrs` / `300 min` · `12.50%`)

| Time Block | Duration | Module & Concrete Programs | IDs | Exit Criterion |
|---|---:|---|---|---|
| **7.1** `0:00–1:30` | `90m (1.50h)` | **Module 5 — Lists (`P24`–`P36`):** `P24` list len w/o `len()`, `P25` sum w/o `sum()` **`*`** & multiply all, `P26` average, `P27` min & max, `P28` 2nd largest (handle dupes & `<2` distinct!), `P29` swap 1st/last, `P30` reverse list (in-place two-pointer), `P31` sort asc/desc **`*`** (bubble/selection sort, state `O(n²)`), `P32` merge 2 lists, `P33` even/odd count, `P34` count occurrences, `P35` missing num (`n(n+1)//2`), `P36` remove duplicates preserving order. | `P24`–`P36` | Zero forbidden shortcuts (`sum()`, `.sort()`, `len()`) in manual solutions |
| **7.2** `1:30–2:15` | `45m (0.75h)` | **Module 6 — Dicts & Sets (`P37`–`P39`):** `P37` char frequency, repeated & first non-repeated char, `P38` anagram (freq dict vs `sorted()`, normalize case/spaces), `P39` common elements between lists/strings (set intersection & order-preserving). | `P37`–`P39` | Explain `O(n)` hash lookup advantage over nested `O(n²)` loops |
| **7.3** `2:15–3:00` | `45m (0.75h)` | **Module 7 — Functions & Recursion (`P40`–`P44`):** `P40` square fn, `P41` prime fn, `P42` recursive factorial (base case `0/1`), `P43` recursive Fibonacci (note exponential `O(2^n)` + memoization tip), `P44` count vowels fn. Run `python3 python_44_programs.py` and verify all assertions pass. | `P40`–`P44` | 44/44 Python programs implemented & self-test passes with exit 0 |
| **7.4** `3:00–4:30` | `90m (1.50h)` | **⏱️ Final Integrated Mock Exam:**<br>• **60m SQL:** 6 mixed queries (e.g., `Q01`/`Q04`, `Q06` nuance, `Q14`/`Q18`, `Q24`, `Q25`/`Q28`, `Q30`) + 2 theory Qs.<br>• **20m Python:** 3 live problems (e.g., `P11*`, `P15*`, `P28`/`P31*`/`P37`).<br>• **10m Review:** Grade strictly; log final gaps in Error Notebook. | Mock (`Q01`–`Q32`, `P01`–`P44`) | Feel interview-ready under clock pressure |
| **7.5** `4:30–5:00` | `30m (0.50h)` | **Apply-Ready Checklist & Submit Applications:** Walk through Section 8 below, verify resume SQL/Python keywords match what you practiced, **submit applications**, and switch to the Days 8–10+ maintenance loop! | — | Applications submitted + Day 8 scheduled |

**Day 7 Check:** `1.50 + 0.75 + 0.75 + 1.50 + 0.50 = 5.00 hrs`

---

## 5. Days 8–10+ Post-Application Maintenance Plan

Because your interview date isn't fixed yet, **do not stop studying after applying** — but drop from sprint intensity (`5–6h`) to sustainable sharpness (`1.5–1.75h/day`) on a repeating 3-day rotation.

| Day | Duration | Split | Exact Activities |
|---|---:|---|---|
| **Day 8 — SQL Sharpness** | **`1.75 hrs` (105m)** | MySQL Focus | • `45m` Cold rewrite of 3 weak/Error-Notebook SQL queries (rotate `Q01`, `Q04`, `Q06`, `Q13`, `Q21`, `Q24`).<br>• `30m` Window-function refresher (`Q25`, `Q28`, `Q29`, `Q30`).<br>• `15m` Rapid-fire Section D theory (leftmost index prefix, `EXPLAIN`, 1NF–3NF, ACID).<br>• `15m` Update Error Notebook + verify 1-line rules. |
| **Day 9 — Python Sharpness** | **`1.75 hrs` (105m)** | Python Focus | • `30m` Priority sprint (manual only, no shortcuts): `P02*`, `P07*`, `P09*`, `P10*`, `P11*`, `P13*`, `P15*`.<br>• `45m` Rotate 6–8 items from Lists/Dicts/Recursion (`P25*`, `P28`, `P31*`, `P35`, `P36`, `P37`, `P38`, `P42`, `P43`).<br>• `15m` Edge-case & Big-O verbal drill (empty, ties, negatives, spaces).<br>• `15m` Run `python3 python_44_programs.py` + update Error Notebook. |
| **Day 10 — Mini Integrated Mock** | **`1.50 hrs` (90m)** | 75/25 Mock | • `45m` Timed SQL mini-mock (1 Core + 1 multi-join + 1 window + 1 `Q06`/division).<br>• `25m` Timed Python mini-mock (2 random from `P01`–`P44`, manual logic + test).<br>• `20m` Grade, trim Error Notebook, and reset cycle (`Day 11 → Day 8`). |

> **Day 11+ & Busy-Day Floor:** Repeat **Day 8 → Day 9 → Day 10** (`5.0 hrs` per 3-day cycle). On exhausting days, never break the chain — do a **30-min minimum floor** (1 SQL query + 1 Priority Python problem + 5-min Error Notebook read).
>
> **Once Your Interview Date Drops:**
> - **T-48 hrs:** Run one full 90-min Integrated Mock (60m SQL / 20m Python / 10m review) + re-read all Error Notebook lines.
> - **T-24 hrs:** Light review ONLY — skim ER diagram, `Q01`–`Q06`, `Q25`/`Q28`, 9 Python Priority patterns, Section D theory. Sleep well; do not cram brand-new tricks.

---

## 6. 1-Line Error Notebook Template

Keep this **tight** (1 line per mistake — full solutions already live in your markdown files). A copy also lives inside [study_tracker.html](file:///home/anto/Documents/mysql%20python/study_tracker.html).

```markdown
| Date | Area | ID | Mistake (max 12 words) | Fix Rule (max 12 words) | Reviewed? |
|---|---|---|---|---|---|
| D1 | MySQL | Q05 | Used `NOT IN` on nullable `customer_id`, returned 0 rows | Prefer `NOT EXISTS` or add `WHERE col IS NOT NULL` | [ ] 1x [ ] 2x |
| D2 | MySQL | Q06 | Assumed `> 5000` meant single order, missed `HAVING` total | Ask interviewer: total spend vs top spender vs single order | [ ] 1x [ ] 2x |
| D3 | MySQL | Q01 | `LIMIT 1 OFFSET 1` returned empty set instead of `NULL` | Wrap in `SELECT IFNULL((...), NULL)` or use `DENSE_RANK()` | [ ] 1x [ ] 2x |
| D6 | Python | P11 | Shifted lowercase/digits with `+32` and corrupted characters | Guard `'A' <= ch <= 'Z'` before `chr(ord(ch) + 32)` | [ ] 1x [ ] 2x |
| D7 | Python | P28 | Duplicate max `[10, 10, 5]` returned `10` as 2nd largest | Track `val != first` and guard `< 2` distinct items | [ ] 1x [ ] 2x |
```

**Rule:** Any mistake logged twice automatically becomes **Block 1** of the next day's closed-book recall.

---

## 7. Accountability Rules

1. **No Passive Bingeing:** Never read >15 minutes without writing a query or running Python code.
2. **MySQL Before Python (Strict):** Do not jump ahead to Python on Days 1–5 (only the 15-min env sanity check at end of Day 5). Protect the 75% weight.
3. **Official Python Order Only:** Follow `P01 → P44` (`Mod 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7`) — never jump randomly across photo batches.
4. **8-Minute Struggle Cap:** On practice blocks, struggle cleanly for 8 minutes before peeking; log the gap in Error Notebook, then close the file and rewrite from scratch.
5. **Daily Done Gate:** Never close a day without updating [study_tracker.html](file:///home/anto/Documents/mysql%20python/study_tracker.html) checkboxes and writing at least 1 Error Notebook takeaway.
6. **Interview Clarity Over Ego:** On ambiguous prompts (especially `Q06`, `Q09`, `Q25`), always state your assumption aloud before typing.
7. **Zero Zero-Days Post-Application:** After Day 7, hold the Day 8–10 loop (or the 30-min floor) until the offer is signed.

---

## 8. Apply-Ready Checklist (Day 7 Gate)

- [ ] **MySQL Schema:** Can sketch core PK→FK links across the 14 user-named + 11 companion tables from memory.
- [ ] **Core 6 (`Q01`–`Q06`):** All 6 pass cold inside **30 minutes**, including multi-method `Q01`/`Q04`, `NOT IN` NULL trap (`Q05`), and all 3 `Q06` nuances.
- [ ] **25-Table Multi-Join (`Q07`–`Q24`):** All 18 practiced, output grains verified, relational division (`Q24`) understood.
- [ ] **Windows & Comparisons (`Q25`–`Q32`):** Comfortable with `ROW_NUMBER`/`RANK`/`DENSE_RANK`, `LAG`/`LEAD`, running totals, date gaps, and year-over-year anti-join (`Q31`).
- [ ] **MySQL Theory (Section D):** Can explain execution order, `WHERE` vs `HAVING`, `DELETE`/`TRUNCATE`/`DROP`, `UNION`/`UNION ALL`, `CHAR`/`VARCHAR`, leftmost index prefix, `EXPLAIN`, 1NF–3NF, and ACID.
- [ ] **Python Refresher + All 44 (`P01`–`P44`):** `python3 python_44_programs.py` exits with code **0** and all assertions pass.
- [ ] **Python 9 Priority Items (`*`):** `P02`, `P07`, `P09`, `P10`, `P11`, `P13`, `P15`, `P25`, `P31` written cleanly **without shortcuts** from a blank editor.
- [ ] **Integrated Mock Completed:** Day 7 Final Mock (60m SQL / 20m Python / 10m review) finished & graded.
- [ ] **Applications Submitted:** Resume reflects verified SQL/Python skills; applications sent; **Day 8** maintenance block on calendar.

---

## 9. Complete ID Coverage Index (`Q01`–`Q32` & `P01`–`P44`)

| Category | Exact IDs Covered | Primary Day(s) |
|---|---|---|
| **MySQL Core 6** | `Q01` (2nd highest salary), `Q02` (dup emails), `Q03` (largest # orders), `Q04` (dept highest salary), `Q05` (never ordered), `Q06` (order > 5000 nuance) | Days 1–3, Day 5 mock |
| **MySQL 25-Table (`Q07`–`Q24`)** | `Q07` (category rev), `Q08` (unordered products), `Q09` (best-selling product), `Q10` (city AOV), `Q11` (emp > mgr self-join), `Q12` (payment status), `Q13` (underpaid orders), `Q14` (promo discount & rev), `Q15` (abandoned cart value), `Q16` (wishlisted not bought), `Q17` (top-rated ≥3 reviews), `Q18` (shipper late deliveries), `Q19` (low stock across warehouses), `Q20` (5-table invoice), `Q21` (most-returned & refunds), `Q22` (suppliers >50k), `Q23` (coupon + above-AOV), `Q24` (relational division — all categories) | Days 1–5 |
| **MySQL Window/Compare (`Q25`–`Q32`)** | `Q25` (top-3/category), `Q26` (spend > avg customer), `Q27` (running cumulative rev), `Q28` (MoM growth `LAG()`), `Q29` (2nd most recent order), `Q30` (days gap), `Q31` (bought 2025 not 2026), `Q32` (emp > dept avg salary) | Days 3–5 |
| **Python Mod 1–3 (`P01`–`P05`)** | `P01` (swap 2 nums), `P02*` (greatest of 3), `P03` (prime), `P04` (factorial loop), `P05` (fibonacci loop) | Day 6 |
| **Python Mod 4A Strings Core (`P06`–`P12`)** | `P06` (len str), `P07*` (reverse str), `P08` (palindrome), `P09*` (remove spaces), `P10*` (upper/lower), `P11*` (cap→small ASCII), `P12` (capitalize first) | Day 6 |
| **Python Mod 4B Strings Counts (`P13`–`P23`)** | `P13*` (vowels), `P14` (consonants), `P15*` (words), `P16` (chars), `P17` (count upper/lower), `P18` (char exists), `P19` (count occurrence), `P20` (replace word), `P21` (only alphabets), `P22` (special chars), `P23` (longest word) | Day 6 |
| **Python Mod 5 Lists (`P24`–`P36`)** | `P24` (list len w/o `len()`), `P25*` (sum w/o `sum()` & mul), `P26` (avg), `P27` (min & max), `P28` (2nd largest), `P29` (swap 1st/last), `P30` (reverse list), `P31*` (sort asc/desc), `P32` (merge 2 lists), `P33` (even/odd count), `P34` (count occurrences), `P35` (missing num), `P36` (remove dupes preserving order) | Day 7 |
| **Python Mod 6 Dicts/Sets (`P37`–`P39`)** | `P37` (char freq/repeated/non-repeated), `P38` (anagram), `P39` (common elements) | Day 7 |
| **Python Mod 7 Fns/Recursion (`P40`–`P44`)** | `P40` (square fn), `P41` (prime fn), `P42` (recursive factorial), `P43` (recursive fibonacci), `P44` (count vowels fn) | Day 7 |
| **9 Python Priority Items (`*`)** | `P02*`, `P07*`, `P09*`, `P10*`, `P11*`, `P13*`, `P15*`, `P25*`, `P31*` | Day 6 (7 items) + Day 7 (2 items) + Day 9 sprint |
