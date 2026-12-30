# Day 1 — SQL Basics Refresher, Execution Order & Joins Practice

> **Rule:** Read the prompt → **collapse/hide the answer** → write SQL yourself → click **Show Answer** to check.

---

## Part 1 — Fast Basics Refresher (15 min)

Keep these syntax basics crisp before jumping into joins:

```sql
-- Distinct values + filtering + NULL check + sorting + pagination
SELECT DISTINCT city, state
FROM ADDRESSES
WHERE country = 'India'
  AND postal_code LIKE '4%'
  AND street_line1 IS NOT NULL
ORDER BY city ASC
LIMIT 5 OFFSET 0;
```

- Always use **`IS NULL` / `IS NOT NULL`** (never `= NULL` or `!= NULL`).
- `BETWEEN a AND b` is **inclusive** on both ends (`a <= x <= b`).
- `LIKE 'A%'` starts with `A`; `LIKE '%kit%'` contains `kit`; `_` matches 1 single char.

---

## Part 2 — SQL Logical Execution Order (Memorize!)

Written order ≠ Execution order!

1. **`FROM` / `JOIN`** — build working rows & apply `ON`
2. **`WHERE`** — filter individual rows *(cannot use `SELECT` aliases or aggregates!)*
3. **`GROUP BY`** — group rows
4. **`HAVING`** — filter groups
5. **Window functions** (`OVER (...)`)
6. **`SELECT`** — compute expressions & assign aliases
7. **`DISTINCT`** — remove duplicate output rows
8. **`ORDER BY`** — sort *(can use `SELECT` aliases!)*
9. **`LIMIT` / `OFFSET`** — trim output

> **Classic `LEFT JOIN` + `WHERE` Trap:** Filtering the right table inside `WHERE` (like `WHERE o.order_status = 'Delivered'`) drops unmatched `NULL` rows and silently turns your `LEFT JOIN` into an `INNER JOIN`! Put right-table conditions inside the **`ON`** clause (or handle `NULL` carefully in `CASE WHEN`).

---

## Part 3 — Join Types Primer

| Join | Returns |
|---|---|
| `INNER JOIN` | Only matching rows from both tables |
| `LEFT JOIN` | All left rows + matching right rows (`NULL` if no match) |
| `RIGHT JOIN` | All right rows + matching left rows (`NULL` if no match) |
| `CROSS JOIN` | Every combination (Cartesian product — `m × n` rows) |
| **Self-Join** | Table joined to itself using two aliases (e.g. `EMPLOYEES e` + `EMPLOYEES m`) |
| **Anti-Join** | `LEFT JOIN ... WHERE right.pk IS NULL` (finds rows with **no match**) |
| **`FULL OUTER JOIN`** | Not native in MySQL — emulate with `LEFT JOIN ... UNION SELECT ... RIGHT JOIN` |

---

## Part 4 — Day 1 Practice Queries (`Q05`, `Q07`, `Q08`, `Q10`, `Q11`, `Q12`, `Q20`)

### `Q05` — Customers Who Never Ordered (`CUSTOMERS`, `ORDERS`)
**Prompt:** List all customers who have placed **zero** orders (`customer_id`, `first_name`, `last_name`, `email`). Solve using **`LEFT JOIN ... IS NULL`**. *(Day 3 covers `NOT EXISTS` and the `NOT IN` NULL trap too!)*

<details>
<summary>Show Answer</summary>

```sql
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
LEFT JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
ORDER BY c.customer_id;
```

- **Verified result:** `Neha Kapoor` (`id = 6`), `Meera Pillai` (`10`), `Vikram Singh` (`11`).
- **Tip:** Check `o.order_id IS NULL` (the right table's **primary key**), not a nullable column.
</details>

---

### `Q08` — Unordered Products (`PRODUCTS`, `CATEGORIES`, `ORDERDETAILS`)
**Prompt:** Find all products that have **never** appeared in any order. Show `product_id`, `sku`, `product_name`, `category_name`, `unit_price`.

<details>
<summary>Show Answer</summary>

```sql
SELECT p.product_id, p.sku, p.product_name, cat.category_name, p.unit_price
FROM PRODUCTS p
INNER JOIN CATEGORIES cat ON cat.category_id = p.category_id
LEFT JOIN ORDERDETAILS od ON od.product_id = p.product_id
WHERE od.order_detail_id IS NULL
ORDER BY p.product_id;
```

- **Verified result:** `Winter Trench Coat` (`10`), `Smart Rowing Machine` (`16`).
- **Tip:** Same anti-join pattern as `Q05`!
</details>

---

### `Q12` — Payment Status Summary (`PAYMENTS`)
**Prompt:** Show each `payment_status` with its transaction count, total amount, and average amount, ordered by total amount descending.

<details>
<summary>Show Answer</summary>

```sql
SELECT
    payment_status,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount,
    ROUND(AVG(amount), 2) AS avg_amount
FROM PAYMENTS
GROUP BY payment_status
ORDER BY total_amount DESC;
```

- **Verified result:** `Completed` (`18`, `160070.00`), `Refunded` (`1`, `4500.00`), `Failed` (`1`, `4000.00`), `Pending` (`1`, `4000.00`).
</details>

---

### `Q07` — Category Revenue (4-Table Join)
**Prompt:** List **every** category with total valid `units_sold` and `gross_revenue` (excluding `'Cancelled'` and `'Returned'` orders). Keep categories even if they have 0 sales.

<details>
<summary>Show Answer</summary>

```sql
SELECT
    cat.category_id,
    cat.category_name,
    COALESCE(SUM(CASE WHEN o.order_id IS NOT NULL THEN od.quantity ELSE 0 END), 0) AS units_sold,
    COALESCE(SUM(CASE WHEN o.order_id IS NOT NULL THEN od.line_total ELSE 0 END), 0.00) AS gross_revenue
FROM CATEGORIES cat
LEFT JOIN PRODUCTS p ON p.category_id = cat.category_id
LEFT JOIN ORDERDETAILS od ON od.product_id = p.product_id
LEFT JOIN ORDERS o
    ON o.order_id = od.order_id
   AND o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY cat.category_id, cat.category_name
ORDER BY gross_revenue DESC;
```

- **Verified result:** `Electronics` (`107200.00`), `Home & Kitchen` (`31500.00`), `Fitness` (`15200.00`), `Apparel` (`12900.00`), `Books` (`5350.00`). Total = `172150.00`.
- **Gotcha:** Putting the status filter only in `LEFT JOIN ... ON` still leaves `od.line_total` for returned order `#9` (`4500.00`)! Checking `CASE WHEN o.order_id IS NOT NULL` prevents that bug.
</details>

---

### `Q10` — City Average Order Value (`ORDERS`, `ADDRESSES`)
**Prompt:** Calculate `order_count`, `avg_order_value` (AOV), and `city_revenue` per shipping city (exclude `'Cancelled'` and `'Returned'` orders).

<details>
<summary>Show Answer</summary>

```sql
SELECT
    a.city,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(AVG(o.total_amount), 2) AS avg_order_value,
    SUM(o.total_amount) AS city_revenue
FROM ORDERS o
INNER JOIN ADDRESSES a ON a.address_id = o.shipping_address_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY a.city
ORDER BY avg_order_value DESC;
```

- **Verified result:** `Bengaluru` (`14217.50`), `Kolkata` (`12700.00`), `Mumbai` (`10983.33`), `Pune` (`7000.00`), `Chennai` (`4700.00`), `Hyderabad` (`4200.00`), `Delhi` (`2400.00`).
- **Fan-out warning:** Join `ADDRESSES` on **`o.shipping_address_id`**, NOT `o.customer_id` — customers with both `Home` and `Work` addresses would duplicate orders!
</details>

---

### `Q11` — Employees Earning More Than Their Manager (Self-Join)
**Prompt:** Return employees whose salary is strictly higher than their manager's salary, along with manager name, both salaries, and the difference.

<details>
<summary>Show Answer</summary>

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

- **Verified result:** `Rohan Kapoor` (`140000`) > `Priya Nair` (`130000`); `Meera Joshi` (`118000`) > `Dev Patel` (`110000`).
- **Tip:** `INNER JOIN` automatically excludes the CEO (`manager_id IS NULL`).
</details>

---

### `Q20` — 5-Table Order Invoice (`CUSTOMERS`, `ORDERS`, `ORDERDETAILS`, `PRODUCTS`, `PAYMENTS`)
**Prompt:** Build an invoice view for `order_id = 1` showing customer name, line items (`product_name`, `quantity`, `unit_price`, `line_total`), `invoice_total`, payment methods, and total completed `amount_paid` — **without multiplying line items** if an order has 2+ payment rows.

<details>
<summary>Show Answer</summary>

```sql
WITH payment_summary AS (
    SELECT
        order_id,
        MAX(payment_status) AS latest_status,
        GROUP_CONCAT(DISTINCT payment_method ORDER BY payment_method SEPARATOR ', ') AS payment_methods,
        SUM(CASE WHEN payment_status = 'Completed' THEN amount ELSE 0 END) AS amount_paid
    FROM PAYMENTS
    GROUP BY order_id
)
SELECT
    o.order_id,
    DATE(o.order_date) AS order_date,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    p.product_name,
    od.quantity,
    od.unit_price,
    od.line_total,
    o.total_amount AS invoice_total,
    ps.payment_methods,
    ps.amount_paid
FROM ORDERS o
LEFT JOIN CUSTOMERS c ON c.customer_id = o.customer_id
INNER JOIN ORDERDETAILS od ON od.order_id = o.order_id
INNER JOIN PRODUCTS p ON p.product_id = od.product_id
LEFT JOIN payment_summary ps ON ps.order_id = o.order_id
WHERE o.order_id = 1
ORDER BY p.product_name;
```

- **Why the CTE?** Order `#19` has 2 payment rows (`Failed` + `Pending`). Pre-aggregating `PAYMENTS` per `order_id` prevents row fan-out!
- **Tip:** `LEFT JOIN CUSTOMERS` also keeps guest order `#20` (`customer_id IS NULL`) visible if you remove `WHERE o.order_id = 1`.
</details>

---

## Block 1.6 — Closed-Book Recall

Hide this page and rewrite **`Q05`**, **`Q08`**, **`Q11`**, and **`Q20`** from a blank editor. Log any mistake you catch into `study_tracker.html` → **Error Notebook**!
