# Day 2 — Practice Queries (`Q02`, `Q03`, `Q06`, `Q09`, `Q12`, `Q13`)

> **Rule:** Read the prompt → **collapse/hide the answer** → write SQL yourself → click **Show Answer** to check.

---

### `Q02` — Duplicate Emails (`CUSTOMERS`)
**Prompt:**
1. Find all duplicate emails and their counts.
2. Fetch the full customer rows for those duplicates.
3. Show a **safe MySQL 8.0 `DELETE`** keeping the lowest `customer_id`.

<details>
<summary>Show Answer</summary>

```sql
-- 1) Duplicate email values
SELECT email, COUNT(*) AS occurrence_count
FROM CUSTOMERS
GROUP BY email
HAVING COUNT(*) > 1;

-- 2) Full rows for all duplicates
SELECT c.*
FROM CUSTOMERS c
INNER JOIN (
    SELECT email
    FROM CUSTOMERS
    GROUP BY email
    HAVING COUNT(*) > 1
) dup ON dup.email = c.email
ORDER BY c.email, c.customer_id;

-- 3) Safe MySQL DELETE keeping lowest customer_id
-- (Avoids Error 1093; run ONLY after reassigning child FK rows!)
DELETE c1
FROM CUSTOMERS c1
INNER JOIN CUSTOMERS c2
    ON c1.email = c2.email
   AND c1.customer_id > c2.customer_id;
```

- **Verified result:** `neha.kapoor@example.com` (`2` rows: ids `5, 6`), `rahul.verma@example.com` (`2` rows: ids `3, 4`).
- **Common mistake:** Forgetting that MySQL raises **Error 1093** if you write `DELETE FROM CUSTOMERS WHERE id NOT IN (SELECT MIN(id) FROM CUSTOMERS GROUP BY email)`, AND forgetting child FK references (`ORDERS`, `ADDRESSES`, etc.) pointing to `customer_id = 4`.
</details>

---

### `Q03` — Customer Placed Largest # of Orders (`CUSTOMERS`, `ORDERS`)
**Prompt:** Find the customer(s) with the most non-cancelled orders. Write **both** `LIMIT 1` and a **tie-safe** version!

<details>
<summary>Show Answer</summary>

```sql
-- Method 1: Fast LIMIT 1 (NOT tie-safe!)
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    COUNT(o.order_id) AS order_count
FROM CUSTOMERS c
INNER JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_status <> 'Cancelled'
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY order_count DESC
LIMIT 1;

-- Method 2: Tie-safe DENSE_RANK() (preferred!)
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

- **Verified result (tie-safe):** `Ankit Sharma` (**4**) and `Priya Menon` (**4**).
- **Common mistake:** Using `LIMIT 1` silently drops `Priya Menon`! Always check for ties.
</details>

---

### `Q06` — Customer Order Greater Than 5000 Name (`CUSTOMERS`, `ORDERS`)
**Prompt:** Write **all 3 interpretations** (excluding `'Cancelled'` and `'Returned'` orders):
- **(A)** All customers with total spend > 5000
- **(B)** Single highest-spending customer > 5000
- **(C)** Customers with any *single order* > 5000

<details>
<summary>Show Answer</summary>

```sql
-- Variant (A): All customers with cumulative spend > 5000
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

-- Variant (B): Top spender > 5000
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    SUM(o.total_amount) AS total_spent
FROM CUSTOMERS c
INNER JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY c.customer_id, c.first_name, c.last_name
HAVING SUM(o.total_amount) > 5000
ORDER BY total_spent DESC
LIMIT 1;

-- Variant (C): Single order > 5000
SELECT DISTINCT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    o.order_id,
    o.total_amount
FROM CUSTOMERS c
INNER JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
  AND o.total_amount > 5000
ORDER BY o.total_amount DESC;
```

- **Verified results:**
  - **(A):** 5 rows (`Ankit 62250`, `Priya 56870`, `Divya 14000`, `Sana 12700`, **`Rahul 5700`**)
  - **(B):** 1 row (`Ankit 62250`)
  - **(C):** 7 orders / 4 distinct customers (**`Rahul` excluded!**)
- **Common mistake:** Putting `SUM(o.total_amount) > 5000` inside `WHERE` instead of `HAVING`.
</details>

---

### `Q09` — Best-Selling Product (`PRODUCTS`, `ORDERDETAILS`, `ORDERS`)
**Prompt:** Return the top-selling product (exclude `'Cancelled'` and `'Returned'` orders), showing both `total_units_sold` and `total_revenue`. Note the difference between ranking by units vs revenue!

<details>
<summary>Show Answer</summary>

```sql
SELECT
    p.product_id,
    p.product_name,
    SUM(od.quantity) AS total_units_sold,
    SUM(od.line_total) AS total_revenue
FROM PRODUCTS p
INNER JOIN ORDERDETAILS od ON od.product_id = p.product_id
INNER JOIN ORDERS o
    ON o.order_id = od.order_id
   AND o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY p.product_id, p.product_name
ORDER BY total_units_sold DESC, total_revenue DESC
LIMIT 1;
```

- **Verified result:** By **units** = `Cork Yoga Mat` (**4 units**, `4800.00`). By **revenue** (`ORDER BY total_revenue DESC`) = `UltraBook Pro 14` (**2 units**, `84000.00`).
- **Common mistake:** Using `COUNT(od.order_detail_id)` instead of `SUM(od.quantity)`! One line item can have `quantity = 2`.
</details>

---

### `Q12` — Payment Status Summary (`PAYMENTS`)
**Prompt:** Quick repeat from Day 1 — show each `payment_status`, count, total amount, and average amount.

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
- **Common mistake:** Forgetting `ORDER BY` or misnaming column `status` instead of `payment_status`.
</details>

---

### `Q13` — Underpaid Orders (`ORDERS`, `PAYMENTS`)
**Prompt:** Find non-cancelled, non-returned orders where total **`Completed`** payments are strictly less than `ORDERS.total_amount`. Show `order_total`, `completed_paid`, and `balance_due`.

<details>
<summary>Show Answer</summary>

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

- **Verified result:**
  - `order_id = 18`: total `6400.00`, paid `4000.00`, **due `2400.00`** (partial payment)
  - `order_id = 19`: total `4000.00`, paid `0.00`, **due `4000.00`** (`Failed` + `Pending` attempts only)
- **Common mistake:** Putting `WHERE p.payment_status = 'Completed'` — that drops orders with **only** `Failed`/`Pending` payments (like Order `#19`!) or **zero** payment rows!
</details>

---

*(Quick Day 2 refresh check: also verify you can still write `Q07` category revenue and `Q10` city AOV from `../Day 1/03_day1_joins_practice.md`!)*
