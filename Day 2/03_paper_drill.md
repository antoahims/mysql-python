# Day 2 — Closed-Book Pen-and-Paper Drill (`75 min`)

Put your laptop aside or turn off autocomplete. Hand-write all 3 prompts on paper, then expand each collapsible check and verify every comma, alias, and `GROUP BY` column!

---

## Prompt 1 — Fix the Buggy `GROUP BY` + `HAVING` Query (`Q06`)

An interviewer hands you this broken query:
```sql
SELECT c.customer_id, c.first_name, SUM(o.total_amount) AS total_spent
FROM CUSTOMERS c
JOIN ORDERS o ON c.customer_id = o.customer_id
WHERE SUM(o.total_amount) > 5000
  AND o.order_status != 'Cancelled'
GROUP BY c.customer_id;
```
List **all 3 bugs** (one `ONLY_FULL_GROUP_BY`, one `WHERE`/`HAVING`, one business-logic nuance) and write the clean corrected version for **all customers with total spend > 5000** (excluding `Cancelled` and `Returned`).

<details>
<summary>Show Answer</summary>

**3 Bugs:**
1. **`WHERE SUM(o.total_amount) > 5000`** → aggregate cannot go in `WHERE`; move to `HAVING`.
2. **`GROUP BY c.customer_id`** → add `c.first_name` (and `c.last_name` if selected) for strict `ONLY_FULL_GROUP_BY` compliance.
3. **Missing `'Returned'` + ambiguity:** Exclude `'Returned'` as well, and clarify out loud whether the interviewer wants Variant (A) total > 5000, (B) top spender > 5000, or (C) single order > 5000.

```sql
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
</details>

---

## Prompt 2 — Duplicate Cleanup on Paper (`Q02`)

Write:
1. Query returning duplicate emails in `CUSTOMERS`.
2. A safe MySQL `DELETE` that keeps the **smallest `customer_id`** without triggering Error 1093.
3. One sentence explaining what happens in production if you run that `DELETE` before updating `ORDERS`.

<details>
<summary>Show Answer</summary>

```sql
-- 1) Find duplicate emails
SELECT email, COUNT(*) AS occurrence_count
FROM CUSTOMERS
GROUP BY email
HAVING COUNT(*) > 1;

-- 2) Safe MySQL DELETE
DELETE c1
FROM CUSTOMERS c1
INNER JOIN CUSTOMERS c2
    ON c1.email = c2.email
   AND c1.customer_id > c2.customer_id;
```

**3) Foreign-key note:** Child tables (`ORDERS`, `ADDRESSES`, `CART`, `WISHLIST`, `REVIEW`, `CUSTOMERCOUPONS`) reference `CUSTOMERS.customer_id`, so deleting `customer_id = 4` fails with a FK constraint error until child rows are merged/reassigned to `customer_id = 3`.
</details>

---

## Prompt 3 — Underpaid Orders with `CASE WHEN` (`Q13`)

Write a query from scratch returning every valid order (`order_status NOT IN ('Cancelled', 'Returned')`) whose total `Completed` payment is less than `ORDERS.total_amount`. Make sure Order `#19` (which has 1 `Failed` + 1 `Pending` payment) **still shows up** with `completed_paid = 0.00`!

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

**Expected output:** `order_id = 19` (`due 4000.00`), `order_id = 18` (`due 2400.00`).
</details>

---

**Grading Rule:** Any line you missed on paper? Copy it as a **1-line fix rule** in `study_tracker.html` → **Error Notebook**!
