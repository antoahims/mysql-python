# Day 2 Guide — Aggregates, `GROUP BY`, `HAVING`, `CASE WHEN` & `Q06` Nuance

---

## 1. Aggregate Functions (Know the `NULL` Rules!)

| Function | Behavior with `NULL` | Classic Interview Gotcha |
|---|---|---|
| `COUNT(*)` | **Counts `NULL` rows** | Total number of rows in the group |
| `COUNT(col)` | **Skips `NULL`s** | `COUNT(manager_id)` returns `12` even though `EMPLOYEES` has `13` rows (CEO is `NULL`!) |
| `COUNT(DISTINCT col)` | Skips `NULL`s, deduplicates | Use in relational division (`Q24`) and unique customer counts |
| `SUM(col)` | Skips `NULL`s | All-`NULL` group returns `NULL` (wrap with `COALESCE(..., 0)`) |
| `AVG(col)` | Skips `NULL`s in numerator **AND** denominator! | `[10, NULL, 20]` → `AVG = 15`, NOT `10` |
| `MIN(col)` / `MAX(col)` | Skips `NULL`s | Also work on dates and strings |

---

## 2. `ONLY_FULL_GROUP_BY` Rule (MySQL 8.0 Default!)

Every column in your `SELECT` list must be either:
1. Inside an aggregate function (`SUM`, `COUNT`, `MAX`, `AVG`, ...), **OR**
2. Listed in your `GROUP BY` clause *(or functionally dependent on a grouped PK)*.

```sql
-- BAD in MySQL 8.0: first_name isn't grouped or aggregated
SELECT customer_id, first_name, COUNT(*) FROM ORDERS GROUP BY customer_id;

-- GOOD:
SELECT c.customer_id, c.first_name, COUNT(o.order_id) AS order_count
FROM CUSTOMERS c
INNER JOIN ORDERS o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.first_name;
```

---

## 3. `WHERE` vs `HAVING`

| Feature | `WHERE` | `HAVING` |
|---|---|---|
| Runs when? | **Before** `GROUP BY` | **After** `GROUP BY` |
| Filters what? | Individual rows | Aggregated groups |
| Allows `SUM` / `COUNT` / `AVG`? | ❌ No | ✅ Yes |
| Performance tip | Filter status/dates in `WHERE` early to shrink rows before grouping | Put only aggregate checks in `HAVING` |

> Quick test: *"Exclude `'Cancelled'` orders"* → **`WHERE`**. *"Keep customers whose total spend > 5000"* → **`HAVING`**.

---

## 4. Conditional Aggregation (`CASE WHEN`)

Turn rows into side-by-side counts or totals inside one table scan:

```sql
SELECT
    o.order_id,
    SUM(CASE WHEN p.payment_status = 'Completed' THEN p.amount ELSE 0 END) AS completed_paid,
    SUM(CASE WHEN p.payment_status = 'Failed'    THEN 1 ELSE 0 END)        AS failed_attempts
FROM ORDERS o
LEFT JOIN PAYMENTS p ON p.order_id = o.order_id
GROUP BY o.order_id;
```

---

## 5. Crystal-Clear `Q06` Interview Nuance (`"Customer order greater than 5000 name"`)

> **Say this in the interview before typing:**  
> *"Quick check — do you want (A) all customers whose total spend is over 5000, (B) only the single top spender over 5000, or (C) customers who placed at least one single order over 5000?"*

| Variant | SQL Filter | What It Returns on Our Seed Data | Includes **Rahul** (`2900 + 2800 = 5700`)? |
|---|---|---|---|
| **(A)** Total spend > 5000 | `HAVING SUM(o.total_amount) > 5000` | **5 customers** (`Ankit`, `Priya`, `Divya`, `Sana`, `Rahul`) | **✅ YES** |
| **(B)** Top spender > 5000 | `HAVING SUM(o.total_amount) > 5000 ORDER BY total_spent DESC LIMIT 1` | **1 customer** (`Ankit Sharma` — `62250.00`) | ❌ No |
| **(C)** Single order > 5000 | `WHERE o.total_amount > 5000` | **7 orders / 4 customers** (`Ankit`, `Priya`, `Divya`, `Sana`) | **❌ NO** |

Remember **why** `Rahul Verma` is in our seed data: he has **two orders under 5000** (`2900` + `2800` = `5700`), so he proves the exact difference between **`HAVING SUM(...) > 5000`** and **`WHERE total_amount > 5000`**!
