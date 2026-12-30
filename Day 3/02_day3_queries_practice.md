# Day 3 — Practice Queries (`Q01`, `Q04`, `Q05`, `Q23`, `Q24`, `Q26`, `Q31`, `Q32`)

> **Rule:** Read the prompt → **collapse/hide the answer** → write SQL yourself → click **Show Answer** to check.

---

### `Q01` — Second Highest Salary — 3 Methods (`EMPLOYEES`)
**Prompt:** Return the 2nd highest **distinct** salary (`NULL` if fewer than 2 distinct salaries exist). Solve with:
1. Nested subquery (`< MAX`)
2. `LIMIT 1 OFFSET 1` wrapped in `IFNULL`
3. `DENSE_RANK()` (returning all tied employees!)

<details>
<summary>Show Answer</summary>

```sql
-- Method 1: Nested subquery
SELECT MAX(salary) AS second_highest_salary
FROM EMPLOYEES
WHERE salary < (SELECT MAX(salary) FROM EMPLOYEES);

-- Method 2: LIMIT 1 OFFSET 1 + IFNULL (returns NULL instead of empty set)
SELECT IFNULL(
    (
        SELECT DISTINCT salary
        FROM EMPLOYEES
        ORDER BY salary DESC
        LIMIT 1 OFFSET 1
    ),
    NULL
) AS second_highest_salary;

-- Method 3: DENSE_RANK() (generalizes to Nth highest & handles ties)
WITH ranked_salaries AS (
    SELECT
        employee_id,
        first_name,
        last_name,
        salary,
        DENSE_RANK() OVER (ORDER BY salary DESC) AS sal_rank
    FROM EMPLOYEES
)
SELECT employee_id, first_name, last_name, salary
FROM ranked_salaries
WHERE sal_rank = 2;
```

- **Verified result:** Scalar = **`140000.00`**. Method 3 returns **all 3 tied employees**: `Rohan Kapoor`, `Neha Sharma`, `Karan Verma`.
</details>

---

### `Q04` — Department Highest Salary — 2 Methods (`DEPARTMENTS`, `EMPLOYEES`)
**Prompt:** Return the highest-paid employee(s) in every department using:
1. Multi-column `IN` subquery
2. `DENSE_RANK() PARTITION BY`

<details>
<summary>Show Answer</summary>

```sql
-- Method 1: Multi-column IN
SELECT
    d.department_name,
    CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
    e.salary
FROM EMPLOYEES e
INNER JOIN DEPARTMENTS d ON d.department_id = e.department_id
WHERE (e.department_id, e.salary) IN (
    SELECT department_id, MAX(salary)
    FROM EMPLOYEES
    GROUP BY department_id
)
ORDER BY d.department_name, employee_name;

-- Method 2: DENSE_RANK() partitioned by department
WITH dept_ranked AS (
    SELECT
        d.department_name,
        CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
        e.salary,
        DENSE_RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS rnk
    FROM EMPLOYEES e
    INNER JOIN DEPARTMENTS d ON d.department_id = e.department_id
)
SELECT department_name, employee_name, salary
FROM dept_ranked
WHERE rnk = 1
ORDER BY department_name, employee_name;
```

- **Verified result (6 rows):** Engineering (`Aarav 180k`), Finance (`Siddharth 125k`), Operations (`Meera 118k`), **Sales tie (`Karan 140k`, `Neha 140k`)**, Support (`Pooja 90k`).
</details>

---

### `Q05` — Customers Who Never Ordered — All 3 Methods (`CUSTOMERS`, `ORDERS`)
**Prompt:** Solve using `LEFT JOIN ... IS NULL`, `NOT EXISTS`, and **safe** `NOT IN` (handling Order `#20`'s `NULL` `customer_id`).

<details>
<summary>Show Answer</summary>

```sql
-- Method 1: LEFT JOIN ... IS NULL
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
LEFT JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
ORDER BY c.customer_id;

-- Method 2: NOT EXISTS (safest!)
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
WHERE NOT EXISTS (
    SELECT 1
    FROM ORDERS o
    WHERE o.customer_id = c.customer_id
)
ORDER BY c.customer_id;

-- Method 3: Safe NOT IN (must filter out NULL!)
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
WHERE c.customer_id NOT IN (
    SELECT o.customer_id
    FROM ORDERS o
    WHERE o.customer_id IS NOT NULL
)
ORDER BY c.customer_id;
```

- **Verified result:** `Neha Kapoor` (`6`), `Meera Pillai` (`10`), `Vikram Singh` (`11`).
</details>

---

### `Q23` — Coupon Users with Above-AOV Spending (`COUPONS`, `CUSTOMERCOUPONS`)
**Prompt:** Find customers who **redeemed a coupon** (`is_redeemed = 1`) AND whose average order value exceeds the **global AOV** (exclude `'Cancelled'` and `'Returned'` orders).

<details>
<summary>Show Answer</summary>

```sql
WITH global_aov AS (
    SELECT AVG(total_amount) AS aov
    FROM ORDERS
    WHERE order_status NOT IN ('Cancelled', 'Returned')
)
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    cp.coupon_code,
    ROUND(AVG(o.total_amount), 2) AS customer_aov,
    ROUND(ga.aov, 2) AS global_aov,
    SUM(o.total_amount) AS total_spend
FROM CUSTOMERS c
INNER JOIN CUSTOMERCOUPONS cc
    ON cc.customer_id = c.customer_id
   AND cc.is_redeemed = 1
INNER JOIN COUPONS cp ON cp.coupon_id = cc.coupon_id
INNER JOIN ORDERS o
    ON o.customer_id = c.customer_id
   AND o.order_status NOT IN ('Cancelled', 'Returned')
CROSS JOIN global_aov ga
GROUP BY c.customer_id, c.first_name, c.last_name, cp.coupon_code, ga.aov
HAVING AVG(o.total_amount) > ga.aov
ORDER BY customer_aov DESC;
```

- **Verified result (global AOV = `8761.58`):** `Ankit Sharma` (`VIP1000`, `15562.50`), `Priya Menon` (`VIP1000`, `14217.50`), `Sana Khan` (`SAVE300`, `12700.00`).
</details>

---

### `Q24` — Customers Who Bought From EVERY Category (Relational Division)
**Prompt:** Return customers who have purchased at least one product from **every single category** in `CATEGORIES` (exclude `'Cancelled'` and `'Returned'` orders).

<details>
<summary>Show Answer</summary>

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

- **Verified result:** `Ankit Sharma` (`5` categories), `Priya Menon` (`5` categories).
- **Crucial edge case:** Must be `COUNT(DISTINCT p.category_id)`, never `COUNT(*)`!
</details>

---

### `Q26` — Customers Whose Total Spend > Average Customer Spend
**Prompt:** Calculate each customer's total valid spend (excluding `NULL` guest order & `'Cancelled'`/`'Returned'`), then return only those strictly above the **average customer total spend**.

<details>
<summary>Show Answer</summary>

```sql
WITH customer_spend AS (
    SELECT
        customer_id,
        SUM(total_amount) AS total_spent
    FROM ORDERS
    WHERE customer_id IS NOT NULL
      AND order_status NOT IN ('Cancelled', 'Returned')
    GROUP BY customer_id
)
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    cs.total_spent,
    ROUND((SELECT AVG(total_spent) FROM customer_spend), 2) AS avg_customer_spend
FROM customer_spend cs
INNER JOIN CUSTOMERS c ON c.customer_id = cs.customer_id
WHERE cs.total_spent > (SELECT AVG(total_spent) FROM customer_spend)
ORDER BY cs.total_spent DESC;
```

- **Verified result (avg = `18396.67`):** `Ankit Sharma` (`62250.00`), `Priya Menon` (`56870.00`).
</details>

---

### `Q31` — Customers Who Bought in 2025 But NOT 2026
**Prompt:** Find churned customers who placed at least one order in **2025** and **zero** orders in **2026**. *(Use index-friendly SARGable date ranges!)*

<details>
<summary>Show Answer</summary>

```sql
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    MAX(YEAR(o.order_date)) AS last_order_year
FROM CUSTOMERS c
INNER JOIN ORDERS o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name
HAVING SUM(CASE WHEN o.order_date >= '2025-01-01' AND o.order_date < '2026-01-01' THEN 1 ELSE 0 END) > 0
   AND SUM(CASE WHEN o.order_date >= '2026-01-01' AND o.order_date < '2027-01-01' THEN 1 ELSE 0 END) = 0
ORDER BY c.customer_id;
```

- **Verified result:** `Rahul Verma` (`4`), `Neha Kapoor` (`5`), `Arjun Nair` (`7`).
- **Performance bonus:** Half-open ranges (`>= '2025-01-01' AND < '2026-01-01'`) can use indexes on `order_date`, unlike `YEAR(o.order_date) = 2025`.
</details>

---

### `Q32` — Employees Earning More Than Their Department Average
**Prompt:** Return employees whose salary is strictly greater than the average salary of their own department.

<details>
<summary>Show Answer</summary>

```sql
WITH emp_dept_avg AS (
    SELECT
        e.employee_id,
        CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
        d.department_name,
        e.salary,
        AVG(e.salary) OVER (PARTITION BY e.department_id) AS dept_avg_salary
    FROM EMPLOYEES e
    INNER JOIN DEPARTMENTS d ON d.department_id = e.department_id
)
SELECT
    employee_id,
    employee_name,
    department_name,
    salary,
    ROUND(dept_avg_salary, 2) AS dept_avg_salary,
    ROUND(salary - dept_avg_salary, 2) AS above_avg_by
FROM emp_dept_avg
WHERE salary > dept_avg_salary
ORDER BY department_name, salary DESC;
```

- **Verified result:** Engineering (`Aarav`, `Rohan`, `Priya` > `129000`), Sales (`Neha`, `Karan` > `125000`), Operations (`Meera` > `114000`), Support (`Pooja` > `77500`). Finance has only `Siddharth` (`125000 = avg`), so strictly `>` excludes him.
</details>
