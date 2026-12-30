# Day 3 Guide — Subqueries, `NOT IN` NULL Trap, CTEs, `UNION` & NULL Helpers

---

## 1. Subquery Types

| Type | What It Returns | Example |
|---|---|---|
| **Scalar** | 1 row × 1 column | `WHERE salary < (SELECT MAX(salary) FROM EMPLOYEES)` |
| **Multi-row** | Many rows × 1 column | `WHERE customer_id IN (SELECT customer_id FROM ORDERS)` |
| **Multi-column** | Many rows × N columns | `WHERE (department_id, salary) IN (SELECT department_id, MAX(salary) ...)` |
| **Derived Table** | Temp table in `FROM` | `FROM (SELECT email FROM CUSTOMERS GROUP BY email HAVING COUNT(*) > 1) dup` |
| **Correlated** | Re-runs per outer row (references outer alias) | `EXISTS (SELECT 1 FROM ORDERS o WHERE o.customer_id = c.customer_id)` |

---

## 2. The Famous `NOT IN` NULL Trap (Order `#20` Proof!)

In our seed data, **`order_id = 20`** is a guest checkout with **`customer_id IS NULL`**.

```sql
-- ❌ TRAP: Returns 0 ROWS instead of 3 customers!
SELECT customer_id, first_name
FROM CUSTOMERS
WHERE customer_id NOT IN (SELECT customer_id FROM ORDERS);
```

**Why?** SQL uses three-valued logic (`TRUE`, `FALSE`, `UNKNOWN`):
`6 NOT IN (1, 2, ..., NULL)` evaluates to `6 <> 1 AND 6 <> 2 AND ... AND 6 <> NULL`.
Because `6 <> NULL` is `UNKNOWN`, the whole `AND` chain becomes `UNKNOWN` — so **zero rows match**.

```sql
-- ✅ FIX 1: Filter out NULLs
WHERE c.customer_id NOT IN (SELECT o.customer_id FROM ORDERS o WHERE o.customer_id IS NOT NULL)

-- ✅ FIX 2 (Best!): Use NOT EXISTS — immune to NULLs
WHERE NOT EXISTS (SELECT 1 FROM ORDERS o WHERE o.customer_id = c.customer_id)
```

---

## 3. CTEs (`WITH`)

CTEs make multi-step logic read top-to-bottom like English instead of deeply nested subqueries:

```sql
WITH customer_spend AS (
    SELECT customer_id, SUM(total_amount) AS total_spent
    FROM ORDERS
    WHERE customer_id IS NOT NULL
      AND order_status NOT IN ('Cancelled', 'Returned')
    GROUP BY customer_id
)
SELECT *
FROM customer_spend
WHERE total_spent > (SELECT AVG(total_spent) FROM customer_spend);
```

> **Tip:** Remember you can chain multiple CTEs separated by commas: `WITH cte1 AS (...), cte2 AS (...) SELECT ...`.

---

## 4. `UNION` vs `UNION ALL`

| Operator | Duplicates | Speed | Rule |
|---|---|---|---|
| `UNION` | **Removed** (sorts/hashes) | Slower | Same # of columns & compatible types |
| `UNION ALL` | **Kept** | Faster (prefer when disjoint!) | Same # of columns & compatible types |

*(MySQL tip: emulating `FULL OUTER JOIN` uses `LEFT JOIN ... UNION SELECT ... RIGHT JOIN`.)*

---

## 5. Essential `NULL` Helpers

| Function | What It Does | Common Use |
|---|---|---|
| `IFNULL(expr, fallback)` | MySQL 2-arg helper: returns `fallback` if `expr IS NULL` | `SELECT IFNULL((... LIMIT 1 OFFSET 1), NULL)` (`Q01`) |
| `COALESCE(a, b, c, ...)` | Standard SQL: returns **first non-`NULL`** argument | `COALESCE(SUM(od.line_total), 0.00)` (`Q07`) |
| `NULLIF(a, b)` | Returns `NULL` if `a = b`, else `a` | Division-by-zero shield: `x / NULLIF(denom, 0)` (`Q28`) |
