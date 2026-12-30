# Day 4 Guide — Window Functions, Date Functions & String Functions (MySQL 8.0)

> **Golden Rule:** Unlike `GROUP BY`, a **window function** (`OVER (...)`) computes across related rows **without collapsing** them. And because window functions run *after* `WHERE` and `HAVING`, **never put a window function directly in `WHERE`** — wrap it in a CTE (`WITH ...`) or subquery first.

---

## 1. Anatomy of a Window Function

```sql
<function_name>(...) OVER (
    PARTITION BY <group_cols>      -- optional: resets calculation per group
    ORDER BY <sort_cols>           -- optional: defines ranking / running order
    ROWS BETWEEN ... AND ...       -- optional: defines sliding/running frame
)
```

---

## 2. Ranking Functions — Exact Tie Behavior

For salaries **`[180000, 140000, 140000, 130000]`**:

| Salary | `ROW_NUMBER()` | `RANK()` | `DENSE_RANK()` | `NTILE(2)` |
|---:|---:|---:|---:|---:|
| `180000` | `1` | `1` | `1` | `1` |
| `140000` | `2` | `2` | `2` | `1` |
| `140000` | `3` | `2` | `2` | `2` |
| `130000` | `4` | **`4`** (skips 3!) | **`3`** (no gap!) | `2` |

- **`ROW_NUMBER()`** — Unique sequential numbers (`1, 2, 3, 4`). Best for **strictly 1 row per group** (e.g., `Q29` 2nd most recent order with `order_id DESC` tie-breaker).
- **`RANK()`** — Ties share a rank, **next rank skips** (`1, 2, 2, 4`). Classic leaderboard ranking.
- **`DENSE_RANK()`** — Ties share a rank, **no gaps** (`1, 2, 2, 3`). Best for **"2nd highest"** (`Q01`), **"dept highest"** (`Q04`), and **tie-safe top-3** (`Q25`).
- **`NTILE(n)`** — Splits ordered rows into `n` roughly equal buckets (`1..n`), e.g. quartiles (`NTILE(4)`) or top/bottom half (`NTILE(2)`).

---

## 3. Offset Functions: `LAG()` & `LEAD()`

| Function | Looks At | Common Interview Use |
|---|---|---|
| `LAG(col, 1, default)` | **Previous** row in the partition | MoM revenue growth (`Q28`), gap from previous order (`Q30`) |
| `LEAD(col, 1, default)` | **Next** row in the partition | Time until next order, session end timestamp |

```sql
-- Safe percentage change formula (memorize this!)
ROUND(100.0 * (curr - prev) / NULLIF(prev, 0), 2)
```
- The **first row** of a partition has `LAG(...) = NULL` (and the **last row** has `LEAD(...) = NULL`).
- Always wrap denominators in **`NULLIF(prev, 0)`** to prevent division-by-zero errors.

---

## 4. Running Totals & `ROWS` vs `RANGE`

```sql
SUM(monthly_rev) OVER (
    ORDER BY order_month
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
) AS cumulative_revenue
```

| Frame Type | Behavior on Duplicate `ORDER BY` Values | When to Use |
|---|---|---|
| **`ROWS`** | Physical rows (row-by-row running sum) | **Default choice** — predictable running totals (`Q27`) |
| **`RANGE`** *(SQL default when `ORDER BY` is present!)* | Logical peers (adds all tied rows together at once) | Only when you intentionally want tied keys summed together |

> **Common frame patterns:**
> - Running total: `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`
> - 3-period moving average: `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`

---

## 5. Essential MySQL Date Functions

| Function | Example | Output / Note |
|---|---|---|
| `DATEDIFF(later, earlier)` | `DATEDIFF('2025-12-22', '2025-08-15')` | **`129`** (always later minus earlier!) |
| `TIMESTAMPDIFF(unit, start, end)` | `TIMESTAMPDIFF(MONTH, d1, d2)` | Supports `SECOND`, `MINUTE`, `HOUR`, `DAY`, `MONTH`, `YEAR` |
| `DATE_FORMAT(dt, fmt)` | `DATE_FORMAT(order_date, '%Y-%m')` | `'2025-08'` (great for monthly grouping in `Q27`/`Q28`) |
| `DATE(dt)` | `DATE(order_date)` | Strips time portion from `DATETIME` |
| `DATE_ADD` / `DATE_SUB` | `DATE_SUB(CURDATE(), INTERVAL 30 DAY)` | Rolling lookback windows |
| `YEAR(dt)` / `MONTH(dt)` | `YEAR(order_date)` | Extracts integer year/month |

> **Index / SARGable Tip:** In `WHERE`, avoid wrapping indexed columns in functions!
> - ❌ `WHERE YEAR(order_date) = 2025` *(breaks B-Tree index usage)*
> - ✅ `WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'` *(uses index!)*

---

## 6. Essential MySQL String & NULL Helpers

| Function | Example | Output / Purpose |
|---|---|---|
| `CONCAT(a, ' ', b)` | `CONCAT(first_name, ' ', last_name)` | Join strings (`CONCAT_WS` skips `NULL`s!) |
| `SUBSTRING(s, pos, len)` | `SUBSTRING('TechNova', 1, 4)` | `'Tech'` (1-indexed in SQL!) |
| `TRIM(s)` / `LOWER(s)` / `UPPER(s)` | `LOWER(TRIM(email))` | Clean messy user text / email matching |
| `REPLACE(s, old, new)` | `REPLACE(sku, '-', '')` | Strip or substitute substrings |
| `COALESCE(a, b, 0)` | `COALESCE(SUM(amt), 0.00)` | Returns first non-`NULL` value (standard SQL) |
| `IFNULL(a, fallback)` | `IFNULL(salary, NULL)` | MySQL 2-arg shorthand for `COALESCE` |
| `NULLIF(a, b)` | `NULLIF(prev_month_rev, 0)` | Returns `NULL` if `a = b` (divide-by-zero shield) |
