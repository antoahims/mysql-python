# Day 5 — 75-Minute Timed MySQL Mock Exam

> **Rules:** Set a **75:00** timer in `study_tracker.html`. **No notes, no autocomplete, no AI.** Write all **10 SQL queries + 3 rapid-fire theory answers** first, then expand the answer key to grade yourself.
>
> **Scoring:** **100 points total** — Pass bar: **75+ pts** · Interview-ready target: **85+ pts**.

---

## Exam Prompts (75 Minutes Total)

*(Recommended pacing: ~6 min per SQL query = 60m, ~2 min per theory Q = 6m, review/buffer = 9m.)*

1. **[8 pts — `Q01`]** Return the **2nd highest distinct salary** from `EMPLOYEES` (guaranteeing `NULL` if fewer than 2 distinct salaries exist), **and** mention how to return all tied employees.
2. **[8 pts — `Q03`]** Find the customer(s) who placed the **largest number of non-cancelled orders** — make it **tie-safe**.
3. **[8 pts — `Q05`]** Find all customers who **never ordered**. State in 1 sentence why naive `NOT IN (SELECT customer_id FROM ORDERS)` returns **0 rows** on this schema.
4. **[9 pts — `Q06`]** For *"Customer order greater than 5000 name"*, write **Variant A** (all customers with total spend > 5000) and state how **Variant B** (top spender > 5000) and **Variant C** (single order > 5000) differ.
5. **[8 pts — `Q11`]** Return all **employees earning strictly more than their manager**, showing employee name/salary, manager name/salary, and difference.
6. **[9 pts — `Q13`]** Find all **underpaid valid orders** (where total `'Completed'` payments < `ORDERS.total_amount`), showing `order_total`, `completed_paid`, and `balance_due`.
7. **[9 pts — `Q18`]** For every shipper, show total shipments, late delivered count (`delivered_date > promised_date`), currently delayed count, and **late delivery %** among delivered shipments.
8. **[10 pts — `Q24`]** Find customers who bought from **EVERY category** in `CATEGORIES` (valid orders only).
9. **[9 pts — `Q25`]** Return the **top 3 products by valid revenue per category** (preserving zero-revenue products and ties).
10. **[10 pts — `Q28`]** Calculate **Month-over-Month (MoM) revenue growth %** using `LAG()`, protecting against divide-by-zero.
11. **[4 pts — Theory A]** State the **SQL logical execution order** and why `SELECT` aliases cannot be used in `WHERE`.
12. **[4 pts — Theory B]** Given `INDEX idx_orders_cust_date (customer_id, order_date)`, does `WHERE order_date >= '2026-01-01'` use it? Explain the **leftmost prefix rule** + what `EXPLAIN` `type = ALL` / `Using filesort` mean.
13. **[4 pts — Theory C]** Compare **`DELETE` vs `TRUNCATE` vs `DROP`** (rollback, `AUTO_INCREMENT`, triggers) AND explain **Atomicity + Isolation** in `ACID`.

---

## Answer Key & Self-Grading Rubric (Open Only After Timer Ends!)

<details>
<summary>Show Answer Key — Questions 1–5 (`Q01`, `Q03`, `Q05`, `Q06`, `Q11`)</summary>

### 1. `Q01` — Second Highest Salary (8 pts)
```sql
SELECT IFNULL(
    (
        SELECT DISTINCT salary
        FROM EMPLOYEES
        ORDER BY salary DESC
        LIMIT 1 OFFSET 1
    ),
    NULL
) AS second_highest_salary;
```
- **Ties version:** Use `DENSE_RANK() OVER (ORDER BY salary DESC)` and filter `WHERE sal_rank = 2` (returns `Rohan`, `Neha`, `Karan` at `140000.00`).
- *Rubric:* 4 pts distinct + 2nd highest logic · 2 pts `NULL` guarantee · 2 pts tie-safe `DENSE_RANK()` mention.

### 2. `Q03` — Largest Number of Orders (8 pts)
```sql
WITH customer_orders AS (
    SELECT
        c.customer_id,
        CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
        COUNT(o.order_id) AS order_count,
        DENSE_RANK() OVER (ORDER BY COUNT(o.order_id) DESC) AS rnk
    FROM CUSTOMERS c
    INNER JOIN ORDERS o ON o.customer_id = c.customer_id
    WHERE o.order_status <> 'Cancelled'
    GROUP BY c.customer_id, c.first_name, c.last_name
)
SELECT customer_id, customer_name, order_count
FROM customer_orders
WHERE rnk = 1
ORDER BY customer_id;
```
- **Verified:** `Ankit Sharma` (4) and `Priya Menon` (4).
- *Rubric:* 4 pts correct join/filter/`GROUP BY` · 4 pts tie-safe `DENSE_RANK()` (lose 3 pts if using `LIMIT 1` without mentioning ties).

### 3. `Q05` — Never Ordered + `NOT IN` NULL Trap (8 pts)
```sql
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
WHERE NOT EXISTS (
    SELECT 1
    FROM ORDERS o
    WHERE o.customer_id = c.customer_id
)
ORDER BY c.customer_id;
```
*(Or `LEFT JOIN ORDERS o ... WHERE o.order_id IS NULL`.)*
- **NULL Trap:** Guest `order_id = 20` has `customer_id IS NULL`. In SQL 3-valued logic, `x NOT IN (1, 2, NULL)` evaluates to `UNKNOWN`, returning **0 rows**!
- *Rubric:* 5 pts valid query (`NOT EXISTS` or `LEFT JOIN ... IS NULL`) · 3 pts clear NULL trap explanation.

### 4. `Q06` — Order > 5000 Nuance (9 pts)
```sql
-- Variant A (all customers with total spend > 5000; includes Rahul: 2900 + 2800 = 5700)
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    SUM(o.total_amount) AS total_spent
FROM CUSTOMERS c
INNER JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY c.customer_id, c.first_name, c.last_name
HAVING SUM(o.total_amount) > 5000
ORDER BY total_spent DESC;
```
- **Variant B:** Add `LIMIT 1` (single top spender > 5000 → `Ankit Sharma`, `62250.00`).
- **Variant C:** Filter `WHERE o.total_amount > 5000` (single high-value order → excludes `Rahul Verma`).
- *Rubric:* 5 pts Variant A · 2 pts Variant B · 2 pts Variant C difference explained.

### 5. `Q11` — Employees Earning > Manager (8 pts)
```sql
SELECT
    CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
    e.salary AS employee_salary,
    CONCAT(m.first_name, ' ', m.last_name) AS manager_name,
    m.salary AS manager_salary,
    e.salary - m.salary AS diff_amount
FROM EMPLOYEES e
INNER JOIN EMPLOYEES m ON e.manager_id = m.employee_id
WHERE e.salary > m.salary
ORDER BY diff_amount DESC;
```
- **Verified:** `Rohan Kapoor` (`140k > 130k`), `Meera Joshi` (`118k > 110k`).
- *Rubric:* 5 pts correct self-join direction (`e.manager_id = m.employee_id`) · 3 pts comparison + columns.

</details>

<details>
<summary>Show Answer Key — Questions 6–10 (`Q13`, `Q18`, `Q24`, `Q25`, `Q28`)</summary>

### 6. `Q13` — Underpaid Orders (9 pts)
```sql
SELECT
    o.order_id,
    o.customer_id,
    o.order_status,
    o.total_amount AS order_total,
    COALESCE(SUM(CASE WHEN p.payment_status = 'Completed' THEN p.amount ELSE 0 END), 0.00) AS completed_paid,
    o.total_amount - COALESCE(SUM(CASE WHEN p.payment_status = 'Completed' THEN p.amount ELSE 0 END), 0.00) AS balance_due
FROM ORDERS o
LEFT JOIN PAYMENTS p ON p.order_id = o.order_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY o.order_id, o.customer_id, o.order_status, o.total_amount
HAVING completed_paid < o.total_amount
ORDER BY balance_due DESC;
```
- **Verified:** `order_id = 18` (`2400.00` due), `order_id = 19` (`4000.00` due).
- *Rubric:* 3 pts `LEFT JOIN` · 3 pts conditional `SUM(CASE ...)` · 3 pts `HAVING` comparison.

### 7. `Q18` — Shipper Late Deliveries (9 pts)
```sql
SELECT
    s.shipper_id,
    s.shipper_name,
    COUNT(sh.shipment_id) AS total_shipments,
    SUM(CASE WHEN sh.delivered_date > sh.promised_date THEN 1 ELSE 0 END) AS late_delivered,
    SUM(CASE WHEN sh.delivered_date IS NULL AND sh.shipment_status = 'Delayed' THEN 1 ELSE 0 END) AS currently_delayed,
    ROUND(
        100.0 * SUM(CASE WHEN sh.delivered_date > sh.promised_date THEN 1 ELSE 0 END)
        / NULLIF(SUM(CASE WHEN sh.delivered_date IS NOT NULL THEN 1 ELSE 0 END), 0),
        2
    ) AS late_delivery_pct
FROM SHIPPERS s
LEFT JOIN SHIPMENTS sh ON sh.shipper_id = s.shipper_id
GROUP BY s.shipper_id, s.shipper_name
ORDER BY late_delivery_pct DESC;
```
- *Rubric:* 3 pts `LEFT JOIN` + counts · 3 pts `CASE` flags · 3 pts `NULLIF` safe percentage.

### 8. `Q24` — Relational Division (10 pts)
```sql
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    COUNT(DISTINCT p.category_id) AS categories_bought
FROM CUSTOMERS c
INNER JOIN ORDERS o
    ON o.customer_id = c.customer_id
   AND o.order_status NOT IN ('Cancelled', 'Returned')
INNER JOIN ORDERDETAILS od ON od.order_id = o.order_id
INNER JOIN PRODUCTS p ON p.product_id = od.product_id
GROUP BY c.customer_id, c.first_name, c.last_name
HAVING COUNT(DISTINCT p.category_id) = (SELECT COUNT(*) FROM CATEGORIES)
ORDER BY c.customer_id;
```
- **Verified:** `Ankit Sharma` (5), `Priya Menon` (5).
- *Rubric:* 4 pts 4-table join chain · 3 pts `COUNT(DISTINCT p.category_id)` · 3 pts subquery `= (SELECT COUNT(*) FROM CATEGORIES)`.

### 9. `Q25` — Top 3 Products per Category (9 pts)
```sql
WITH product_revenue AS (
    SELECT
        cat.category_name,
        p.product_name,
        COALESCE(SUM(CASE WHEN o.order_id IS NOT NULL THEN od.line_total ELSE 0 END), 0.00) AS revenue
    FROM CATEGORIES cat
    INNER JOIN PRODUCTS p ON p.category_id = cat.category_id
    LEFT JOIN ORDERDETAILS od ON od.product_id = p.product_id
    LEFT JOIN ORDERS o
        ON o.order_id = od.order_id
       AND o.order_status NOT IN ('Cancelled', 'Returned')
    GROUP BY cat.category_id, cat.category_name, p.product_id, p.product_name
),
ranked_products AS (
    SELECT
        category_name,
        product_name,
        revenue,
        DENSE_RANK() OVER (PARTITION BY category_name ORDER BY revenue DESC) AS rank_in_category
    FROM product_revenue
)
SELECT category_name, rank_in_category, product_name, revenue
FROM ranked_products
WHERE rank_in_category <= 3
ORDER BY category_name, rank_in_category, product_name;
```
- *Rubric:* 3 pts zero-revenue-safe CTE · 3 pts `DENSE_RANK() PARTITION BY` · 3 pts outer `WHERE <= 3`.

### 10. `Q28` — MoM Revenue Growth with `LAG()` (10 pts)
```sql
WITH monthly_revenue AS (
    SELECT
        DATE_FORMAT(order_date, '%Y-%m') AS order_month,
        SUM(total_amount) AS monthly_rev
    FROM ORDERS
    WHERE order_status NOT IN ('Cancelled', 'Returned')
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
),
mom_calc AS (
    SELECT
        order_month,
        monthly_rev,
        LAG(monthly_rev) OVER (ORDER BY order_month) AS prev_month_rev
    FROM monthly_revenue
)
SELECT
    order_month,
    monthly_rev,
    prev_month_rev,
    ROUND(100.0 * (monthly_rev - prev_month_rev) / NULLIF(prev_month_rev, 0), 2) AS mom_growth_pct
FROM mom_calc
ORDER BY order_month;
```
- *Rubric:* 3 pts monthly aggregation · 4 pts `LAG() OVER (ORDER BY ...)` · 3 pts `NULLIF(..., 0)` + `ROUND`.

</details>

<details>
<summary>Show Answer Key — Theory Questions 11–13</summary>

### 11. Theory A — Execution Order (4 pts)
- Order: `FROM/JOIN` → `WHERE` → `GROUP BY` → `HAVING` → Window functions → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT/OFFSET`.
- `SELECT` aliases fail in `WHERE` because `WHERE` runs **before** `SELECT` evaluates expressions and assigns aliases.

### 12. Theory B — Leftmost Prefix & `EXPLAIN` (4 pts)
- **No** — `WHERE order_date >= '2026-01-01'` skips the leftmost column (`customer_id`), so it cannot use `(customer_id, order_date)`.
- `type = ALL` = full table scan (⚠️ slow on large tables). `Using filesort` = extra sorting pass outside the index.

### 13. Theory C — `DELETE`/`TRUNCATE`/`DROP` & `ACID` (4 pts)
- `DELETE` (DML): rollbackable, `WHERE` supported, doesn't reset `AUTO_INCREMENT`, fires triggers.
- `TRUNCATE` (DDL): implicit commit, removes all rows, resets `AUTO_INCREMENT`, no triggers.
- `DROP` (DDL): removes entire table + schema + indexes.
- **Atomicity:** all-or-nothing transaction (`ROLLBACK` on failure). **Isolation:** concurrent transactions don't corrupt/oversell shared rows (MVCC / row locks).

</details>

---

## Score Log

| Score | Verdict | Next Step |
|---|---|---|
| **85–100** | Interview-Ready | Log minor polish notes; start Day 6 Python! |
| **70–84** | Almost There | Re-write every missed query cold tonight + tag top 3 for Day 8. |
| **< 70** | Needs 1 More Pass | Spend +60m re-doing missed patterns before starting Python. |

- **My Score:** `____ / 100` · **Time Taken:** `____ : ____` · **Top 3 Weak Queries:** `_____, _____, _____`
