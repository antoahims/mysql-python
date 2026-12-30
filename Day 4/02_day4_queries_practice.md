# Day 4 Practice — Window Functions & Business Queries (`Q21`, `Q22`, `Q25`, `Q27`–`Q30`)

> **How to use:** Read the prompt → write your query from scratch (no peeking!) → open **Show Answer** → verify output & edge cases → answer the **Say Out Loud** prompt in under 2 minutes.
>
> *(Note: `Q23`, `Q24`, `Q32` were covered on Day 3; `Q19` low-stock is in Day 5 `01_day5_remaining_tables_queries.md`.)*

---

## `Q21` — Most-Returned Products & Refunds (`RETURNS`, `REFUNDS`)

**Prompt:** List returned products showing distinct return events, total units returned, and total amount refunded, sorted from most units returned to least.

- **Watch out for:** A return might not have a refund yet (`LEFT JOIN REFUNDS`), and use `COUNT(DISTINCT r.return_id)` if a return ever splits across multiple partial refunds.

<details>
<summary>Show Answer (`Q21`)</summary>

```sql
SELECT
    p.product_id,
    p.product_name,
    COUNT(DISTINCT r.return_id) AS return_events,
    SUM(r.quantity) AS total_units_returned,
    COALESCE(SUM(rf.refund_amount), 0.00) AS total_refunded
FROM RETURNS r
INNER JOIN PRODUCTS p ON p.product_id = r.product_id
LEFT JOIN REFUNDS rf ON rf.return_id = r.return_id
GROUP BY p.product_id, p.product_name
ORDER BY total_units_returned DESC, total_refunded DESC;
```

- **Verified result:** `Noise-Cancel Headphones` (`2` units, `9000.00`), `4K Webcam` (`1` unit, `5000.00`), `Cork Yoga Mat` (`1` unit, `1200.00`).
- **Say Out Loud:** *"Why did I use `LEFT JOIN REFUNDS` instead of `INNER JOIN`, and why `COUNT(DISTINCT r.return_id)` instead of `COUNT(*)`?"*

</details>

---

## `Q22` — Suppliers Generating Over 50,000 Revenue (`SUPPLIERS`)

**Prompt:** Find all suppliers whose valid (non-cancelled, non-returned) product sales exceed **`50,000`**. Show units sold and total supplier revenue.

<details>
<summary>Show Answer (`Q22`)</summary>

```sql
SELECT
    sp.supplier_id,
    sp.supplier_name,
    SUM(od.quantity) AS units_sold,
    SUM(od.line_total) AS supplier_revenue
FROM SUPPLIERS sp
INNER JOIN PRODUCTS p ON p.supplier_id = sp.supplier_id
INNER JOIN ORDERDETAILS od ON od.product_id = p.product_id
INNER JOIN ORDERS o
    ON o.order_id = od.order_id
   AND o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY sp.supplier_id, sp.supplier_name
HAVING SUM(od.line_total) > 50000
ORDER BY supplier_revenue DESC;
```

- **Verified result:** `TechNova Distributors` (**`107200.00`**).
- **Say Out Loud:** *"Why is `> 50000` in `HAVING` while `order_status NOT IN (...)` is in the join/WHERE filter?"*

</details>

---

## `Q25` — Top 3 Products per Category *(Window)*

**Prompt:** For every category, return the **top 3 products by valid revenue** (include zero-revenue products safely so categories with fewer sales aren't dropped).

- **Hint:** Compute revenue per product in CTE 1 (`GROUP BY`), rank inside CTE 2 (`PARTITION BY category_name`), then filter `<= 3` in the outer `SELECT`.

<details>
<summary>Show Answer (`Q25`)</summary>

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

- **Interview note:** Contrast `DENSE_RANK()` (keeps ties within top 3) vs `ROW_NUMBER()` (strictly 3 rows per category).
- **Say Out Loud:** *"What is the grain of CTE 1, why can't `DENSE_RANK()` go straight inside `WHERE`, and what breaks if I forget `CASE WHEN o.order_id IS NOT NULL`?"*

</details>

---

## `Q27` — Running Cumulative Monthly Revenue *(Window Frame)*

**Prompt:** Show each month's valid revenue (`YYYY-MM`) alongside the **running cumulative total** from the first month onward.

<details>
<summary>Show Answer (`Q27`)</summary>

```sql
WITH monthly_revenue AS (
    SELECT
        DATE_FORMAT(order_date, '%Y-%m') AS order_month,
        SUM(total_amount) AS monthly_rev
    FROM ORDERS
    WHERE order_status NOT IN ('Cancelled', 'Returned')
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT
    order_month,
    monthly_rev,
    SUM(monthly_rev) OVER (
        ORDER BY order_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_revenue
FROM monthly_revenue
ORDER BY order_month;
```

- **Verified result:** Starts `2025-08` (`45950.00` → `45950.00`), ends `2026-06` (`4900.00` → **`166470.00`**).
- **Say Out Loud:** *"Why do I explicitly write `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` instead of relying on the default `RANGE` frame?"*

</details>

---

## `Q28` — Month-over-Month (MoM) Revenue Growth with `LAG()` *(Window)*

**Prompt:** Calculate each month's valid revenue, the previous month's revenue, and the **MoM % growth** rounded to 2 decimals. Protect against divide-by-zero!

<details>
<summary>Show Answer (`Q28`)</summary>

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
    ROUND(
        100.0 * (monthly_rev - prev_month_rev) / NULLIF(prev_month_rev, 0),
        2
    ) AS mom_growth_pct
FROM mom_calc
ORDER BY order_month;
```

- **Edge case:** First month (`2025-08`) returns `NULL` for `prev_month_rev` and `mom_growth_pct`. Wrapping `prev_month_rev` in `NULLIF(..., 0)` shields against division-by-zero.
- **Say Out Loud:** *"What happens if a calendar month has zero orders — does `LAG()` compare to the literal previous month or the previous row with orders?"* *(Great bonus insight: it compares to the previous existing row unless you join a calendar spine!)*

</details>

---

## `Q29` — Second Most Recent Order per Customer *(Window)*

**Prompt:** Return each customer's **2nd most recent order** (exclude customers who have only 1 order).

<details>
<summary>Show Answer (`Q29`)</summary>

```sql
WITH ranked_orders AS (
    SELECT
        o.customer_id,
        CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
        o.order_id,
        o.order_date,
        o.total_amount,
        ROW_NUMBER() OVER (
            PARTITION BY o.customer_id
            ORDER BY o.order_date DESC, o.order_id DESC
        ) AS recency_rank
    FROM ORDERS o
    INNER JOIN CUSTOMERS c ON c.customer_id = o.customer_id
)
SELECT customer_id, customer_name, order_id, order_date, total_amount
FROM ranked_orders
WHERE recency_rank = 2
ORDER BY customer_id;
```

- **Verified result (6 rows):** Single-order customers (`4, 7, 12`) are naturally excluded.
- **Say Out Loud:** *"Why did I pick `ROW_NUMBER()` with `o.order_id DESC` instead of `RANK()`?"*

</details>

---

## `Q30` — Days Gap Between Consecutive Orders per Customer *(Window + Date)*

**Prompt:** For every order belonging to a known customer (`customer_id IS NOT NULL`), display the previous order date and the **number of days** since that previous order.

<details>
<summary>Show Answer (`Q30`)</summary>

```sql
WITH order_gaps AS (
    SELECT
        customer_id,
        order_id,
        DATE(order_date) AS order_date,
        LAG(DATE(order_date)) OVER (
            PARTITION BY customer_id
            ORDER BY order_date ASC, order_id ASC
        ) AS prev_order_date
    FROM ORDERS
    WHERE customer_id IS NOT NULL
)
SELECT
    customer_id,
    order_id,
    prev_order_date,
    order_date,
    DATEDIFF(order_date, prev_order_date) AS days_since_prev_order
FROM order_gaps
ORDER BY customer_id, order_date, order_id;
```

- **Verified example:** `Ankit`'s gap between `2025-08-15` and `2025-12-22` = **`129` days**. Each customer's first order returns `NULL`.
- **Say Out Loud:** *"In MySQL, what order do arguments go in `DATEDIFF(?, ?)` — later first or earlier first? And why do I filter `customer_id IS NOT NULL`?"*

</details>

---

## End-of-Day Closed-Book Check (`30m`)

Close this file, open a blank editor, and rewrite **`Q25`** and **`Q28`** from memory:
- [ ] `Q25` compiles cleanly with both CTEs and zero `LEFT JOIN` status bugs.
- [ ] `Q28` includes `LAG()` + `NULLIF(prev_month_rev, 0)` + `ROUND(..., 2)`.
- [ ] Any error logged as a 1-line rule in `study_tracker.html` → **Error Notebook**.
