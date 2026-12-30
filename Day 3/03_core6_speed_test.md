# Day 3 — ⏱️ 30-Minute Core 6 Speed Test (`Q01`–`Q06`)

**Rules:**
- Set the **30m timer** (5 min per query cap).
- **Closed-book, no AI/autocomplete.**
- Write all 6 answers first, then expand the solution key at the bottom to grade yourself!

---

## Prompts (Prompts Only — Do Not Peek!)

1. **`Q01` (5m):** Return the **2nd highest distinct salary** from `EMPLOYEES` (guarantee `NULL` if fewer than 2 distinct salaries exist). Bonus: tie-safe `DENSE_RANK()` version.
2. **`Q02` (5m):** Find **duplicate emails** in `CUSTOMERS`, show how to list full rows, and write a safe MySQL `DELETE` keeping the lowest `customer_id`.
3. **`Q03` (5m):** Return the customer(s) who placed the **largest number of non-cancelled orders** (make it **tie-safe**!).
4. **`Q04` (5m):** Return the **highest-paid employee(s) in every department** (`DEPARTMENTS`, `EMPLOYEES`).
5. **`Q05` (5m):** Return customers who **never ordered** — write `NOT EXISTS` AND explain the `NOT IN` NULL trap (Order `#20`).
6. **`Q06` (5m):** *"Customer order greater than 5000 name"* — write **(A)** total spend > 5000, **(B)** top spender > 5000, and **(C)** single order > 5000 (excluding `Cancelled`/`Returned`).

---

## Solution Key & Self-Grading (Expand ONLY After 30:00!)

<details>
<summary>Show Answer Key (`Q01`–`Q06`)</summary>

### `Q01`
```sql
SELECT IFNULL(
    (SELECT DISTINCT salary FROM EMPLOYEES ORDER BY salary DESC LIMIT 1 OFFSET 1),
    NULL
) AS second_highest_salary;
```
*(Tie-safe: `140000.00` — `Rohan`, `Neha`, `Karan` via `DENSE_RANK() OVER (ORDER BY salary DESC)` = 2.)*

### `Q02`
```sql
SELECT email, COUNT(*) AS occurrence_count
FROM CUSTOMERS
GROUP BY email
HAVING COUNT(*) > 1;

DELETE c1
FROM CUSTOMERS c1
INNER JOIN CUSTOMERS c2
    ON c1.email = c2.email AND c1.customer_id > c2.customer_id;
```
*(Check: `neha.kapoor@example.com`, `rahul.verma@example.com`.)*

### `Q03`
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
*(Check: `Ankit Sharma` = 4, `Priya Menon` = 4.)*

### `Q04`
```sql
SELECT d.department_name, CONCAT(e.first_name, ' ', e.last_name) AS employee_name, e.salary
FROM EMPLOYEES e
INNER JOIN DEPARTMENTS d ON d.department_id = e.department_id
WHERE (e.department_id, e.salary) IN (
    SELECT department_id, MAX(salary) FROM EMPLOYEES GROUP BY department_id
)
ORDER BY d.department_name, employee_name;
```
*(Check: 6 rows incl. Sales tie `Karan` & `Neha` at `140000`.)*

### `Q05`
```sql
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
WHERE NOT EXISTS (
    SELECT 1 FROM ORDERS o WHERE o.customer_id = c.customer_id
)
ORDER BY c.customer_id;
```
*(Trap: `order_id = 20` has `customer_id IS NULL`, so raw `NOT IN` returns 0 rows. Result: `Neha (6)`, `Meera (10)`, `Vikram (11)`.)*

### `Q06`
```sql
-- (A) Total spend > 5000 (5 rows, includes Rahul 5700)
SELECT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name, SUM(o.total_amount) AS total_spent
FROM CUSTOMERS c INNER JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY c.customer_id, c.first_name, c.last_name
HAVING SUM(o.total_amount) > 5000
ORDER BY total_spent DESC;

-- (B) Top spender > 5000 (1 row: Ankit 62250) -> add LIMIT 1 to (A)

-- (C) Single order > 5000 (7 orders / 4 customers, excludes Rahul!)
SELECT DISTINCT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name, o.order_id, o.total_amount
FROM CUSTOMERS c INNER JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned') AND o.total_amount > 5000
ORDER BY o.total_amount DESC;
```

**Scoring:**
- **6/6 inside 30m:** Core 6 is interview-ready!
- **4–5/6:** Rewrite missed query once tonight + add 1-line fix rule to Error Notebook.
- **≤ 3/6:** Re-run this exact 30m speed test as Block 1 tomorrow morning before Day 4.
</details>
