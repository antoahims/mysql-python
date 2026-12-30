# Final Integrated Mock Exam — 90 Minutes (`60m SQL · 20m Python · 10m Review`)

> **Rules:** Close all guides and run the **`50m` + `25m` timer** (or `90m` wall clock) in [`../study_tracker.html`](../study_tracker.html). Write every answer cold in a blank editor or on paper **before** clicking any **Show Answer** block!

---

## Part 1 — MySQL Exam (`60 min` · `70 pts`)

### SQL 1 (`Q01`) — Second Highest Salary (`10 pts`)
Using `EMPLOYEES`, write **two different methods** to return the 2nd highest *distinct* salary (handling ties and returning `NULL` if fewer than 2 distinct salaries exist).

### SQL 2 (`Q06`) — Customer Order Greater Than 5000 (`10 pts`)
Using `CUSTOMERS` and `ORDERS`, explain the interview ambiguity and write all **three variants**:
- **(A)** All customers with cumulative spend `> 5000`
- **(B)** Only the single top spender with cumulative spend `> 5000`
- **(C)** Customers with at least one *single* order `> 5000`

### SQL 3 (`Q14`) — Promotion Discount & Revenue (`10 pts`)
Using `PROMOTIONS`, `ORDERPROMOTION`, and `ORDERS`, return every promotion (including unused promos with `0` values), its order count, total discount applied, and promo order revenue (excluding `Cancelled`/`Returned` orders).

### SQL 4 (`Q24`) — Relational Division (`10 pts`)
Using `CUSTOMERS`, `ORDERS`, `ORDERDETAILS`, `PRODUCTS`, and `CATEGORIES`, find all customers who bought from **every** category (exclude `Cancelled`/`Returned`).

### SQL 5 (`Q25` or `Q28`) — Top 3 Products per Category (`10 pts`)
Using a CTE and window function, return the top 3 products by revenue per category (tie-safe!). *(Bonus drill: also write `Q28` MoM growth using `LAG()`.)*

### SQL 6 (`Q30`) — Days Gap Between Consecutive Orders (`10 pts`)
Using `ORDERS` (`customer_id IS NOT NULL`), compute each customer's previous order date and days elapsed since their previous order.

### Theory 1 (`5 pts`)
State the **logical SQL execution order** (`FROM` → … → `LIMIT`) and explain why you **cannot** use a `SELECT` alias inside `WHERE` or aggregate inside `WHERE`.

### Theory 2 (`5 pts`)
Compare `ROW_NUMBER()`, `RANK()`, and `DENSE_RANK()` on scores `[100, 90, 90, 80]`.

---

## Part 2 — Python Exam (`20 min` · `30 pts`)

> **Constraint:** Write **manual interview logic** (NO `.lower()`, `.split()`, `.sort()`, `sorted()`, `set()`, or `Counter`) first; then mention the Pythonic shortcut.

### Python 1 (`P11*`) — Capital to Small Manually via ASCII (`10 pts`)
Convert only uppercase ASCII letters (`'A'–'Z'`) to lowercase (`'a'–'z'`) using `ord()` and `chr()`. Leave digits, spaces, and punctuation unchanged.  
*Test:* `"PyThOn 3.12!" -> "python 3.12!"`

### Python 2 (`P15*`) — Count Words (`10 pts`)
Count words in a string that may contain leading, trailing, or consecutive spaces, tabs, and newlines.  
*Test:* `"  one   two\tthree\nfour  " -> 4` | `"   " -> 0`

### Python 3 (`P28` + `P37`) — Second Largest & First Non-Repeated Char (`10 pts`)
Choose **either** (or do both if time remains!):
- **`P28`:** Find the distinct second largest element in one $O(n)$ pass (handle duplicates like `[10, 10, 5]` and negatives like `[-10, -2, -5]`).
- **`P37`:** Build a char frequency dict and return the first non-repeated character (e.g., `"swiss" -> "w"`).

---

## Part 3 — Collapsible Full Answer Key & Scoring Rubric (`10 min` Review)

<details>
<summary>Show Answer — Part 1: MySQL (Q01, Q06, Q14, Q24, Q25, Q28 Bonus, Q30 & Theory)</summary>

### SQL 1 (`Q01`) — Second Highest Salary
```sql
-- Method 1: Nested Subquery
SELECT MAX(salary) AS second_highest_salary
FROM EMPLOYEES
WHERE salary < (SELECT MAX(salary) FROM EMPLOYEES);

-- Method 2: LIMIT/OFFSET wrapped in IFNULL
SELECT IFNULL(
    (
        SELECT DISTINCT salary
        FROM EMPLOYEES
        ORDER BY salary DESC
        LIMIT 1 OFFSET 1
    ),
    NULL
) AS second_highest_salary;

-- Method 3: DENSE_RANK()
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
*(Verified seed scalar: `140000.00`; Method 3 returns all 3 tied employees.)*

### SQL 2 (`Q06`) — Customer Order > 5000 (A / B / C)
```sql
-- (A) All customers with cumulative spend > 5000 (5 rows; includes Rahul 2900+2800=5700)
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

-- (B) Only the single highest spender > 5000 (1 row: Ankit Sharma)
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

-- (C) Single order > 5000 (7 orders / 4 customers; excludes Rahul!)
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

### SQL 3 (`Q14`) — Promotion Discount & Revenue
```sql
SELECT
    pr.promotion_id,
    pr.promo_code,
    pr.promo_name,
    COUNT(op.order_id) AS orders_used,
    COALESCE(SUM(op.discount_applied), 0.00) AS total_discount_given,
    COALESCE(SUM(o.total_amount), 0.00) AS promo_order_revenue
FROM PROMOTIONS pr
LEFT JOIN ORDERPROMOTION op ON op.promotion_id = pr.promotion_id
LEFT JOIN ORDERS o
    ON o.order_id = op.order_id
   AND o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY pr.promotion_id, pr.promo_code, pr.promo_name
ORDER BY promo_order_revenue DESC;
```
*(Key check: put `o.order_status NOT IN (...)` in the `LEFT JOIN ... ON` clause — NOT in `WHERE` — or `MONSOON20` disappears!)*

### SQL 4 (`Q24`) — Relational Division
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
*(Verified seed result: `Ankit Sharma` and `Priya Menon`, 5/5 categories.)*

### SQL 5 (`Q25` + `Q28` Bonus) — Top 3 Products per Category & MoM Growth
```sql
-- Q25: Top 3 products per category (tie-safe DENSE_RANK)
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

-- Q28 Bonus: MoM revenue growth with LAG() + NULLIF()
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

### SQL 6 (`Q30`) — Days Gap Between Orders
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

### Theory 1 & Theory 2
- **Execution order:** `FROM` / `JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT / OFFSET`. Because `WHERE` runs **before** `GROUP BY` and `SELECT`, row-level filters cannot reference aggregates or `SELECT` column aliases.
- **Ranking on `[100, 90, 90, 80]`:**
  - `ROW_NUMBER()`: `1, 2, 3, 4` (no ties)
  - `RANK()`: `1, 2, 2, 4` (leaves gaps after ties)
  - `DENSE_RANK()`: `1, 2, 2, 3` (no gaps after ties)
</details>

<details>
<summary>Show Answer — Part 2: Python (P11*, P15*, P28 & P37)</summary>

### Python 1 (`P11*`) — Capital to Small via ASCII
```python
def p11_upper_to_lower_ascii_manual(s):
    result = ""
    for ch in s:
        code = ord(ch)
        if 65 <= code <= 90:
            result += chr(code + 32)
        else:
            result += ch
    return result
# Pythonic: s.lower()
```

### Python 2 (`P15*`) — Count Words
```python
def p15_count_words_manual(s):
    count = 0
    in_word = False
    for ch in s:
        is_ws = ch in (" ", "\t", "\n", "\r", "\v", "\f")
        if is_ws:
            in_word = False
        elif not in_word:
            count += 1
            in_word = True
    return count
# Pythonic: len(s.split())
```

### Python 3A (`P28`) — Distinct Second Largest ($O(n)$)
```python
def p28_second_largest_manual(nums):
    largest = None
    second = None
    for x in nums:
        if largest is None or x > largest:
            if largest is not None and x != largest:
                second = largest
            largest = x
        elif x != largest and (second is None or x > second):
            second = x
    return second
# Pythonic: u = sorted(set(nums), reverse=True); return u[1] if len(u) >= 2 else None
```

### Python 3B (`P37`) — Char Frequency & First Non-Repeated
```python
def p37_first_non_repeated_manual(s):
    freq = {}
    for ch in s:
        freq[ch] = freq[ch] + 1 if ch in freq else 1
    for ch in freq:
        if freq[ch] == 1:
            return ch
    return None
# Pythonic: from collections import Counter; c = Counter(s); next((k for k, v in c.items() if v == 1), None)
```
</details>

---

## Scoring Rubric (`100 pts` Total)
| Score | Readiness Verdict | Next Action |
|---|---|---|
| **85–100 pts** | **Apply immediately!** | Submit applications today; enter Days 8–10+ maintenance |
| **65–84 pts** | **Apply + targeted polish** | Submit applications today; re-drill missed items tomorrow (Day 8) |
| **< 65 pts** | **One focused review loop** | Fix the exact missed queries/programs in Error Notebook, retry cold tomorrow |
