 # MySQL 8.0 — 25-Table E-Commerce Schema & 32 Solved Interview Queries

> **Companion files:** Load [schema_25tables.sql](file:///home/anto/Documents/mysql%20python/schema_25tables.sql) into MySQL 8.0+ before practicing. Every table name, column name, and sample output below matches that file verbatim.

---

## Table of Contents

1. [25-Table Schema Inventory](#1-25-table-schema-inventory)
2. [Mermaid ER Diagram (All 25 Tables)](#2-mermaid-er-diagram-all-25-tables)
3. [Seed Data & Built-in Interview Edge Cases](#3-seed-data--built-in-interview-edge-cases)
4. [Section A — Core 6 Interview Queries (`Q01`–`Q06`)](#4-section-a--core-6-interview-queries-q01q06)
5. [Section B — 25-Table Multi-Join Queries (`Q07`–`Q24`)](#5-section-b--25-table-multi-join-queries-q07q24)
6. [Section C — Window Functions & Comparisons (`Q25`–`Q32`)](#6-section-c--window-functions--comparisons-q25q32)
7. [Section D — Rapid-Fire MySQL Theory Cheatsheet](#7-section-d--rapid-fire-mysql-theory-cheatsheet)

---

## 1. 25-Table Schema Inventory

All **14 user-named tables** are spelled exactly as requested, paired with **11 companion tables** to complete a realistic production-style e-commerce database.

### 1.1 Organization & People (4 Tables)
| # | Table | Group | Primary Key | Key Foreign Keys / Notes |
|---|---|---|---|---|
| 1 | `DEPARTMENTS` | Companion | `department_id` | Org departments (`Engineering`, `Sales`, `Operations`, `Finance`, `Support`) |
| 2 | `EMPLOYEES` | **User-named** | `employee_id` | `department_id` -> `DEPARTMENTS`; self-FK `manager_id` -> `EMPLOYEES` (NULL for CEO) |
| 3 | `CUSTOMERS` | **User-named** | `customer_id` | `email` intentionally **not UNIQUE** to support duplicate-email practice (`Q02`) |
| 4 | `ADDRESSES` | Companion | `address_id` | `customer_id` -> `CUSTOMERS`; multi-address per customer (`Home`/`Work`) |

### 1.2 Catalog & Supply Chain (5 Tables)
| # | Table | Group | Primary Key | Key Foreign Keys / Notes |
|---|---|---|---|---|
| 5 | `CATEGORIES` | **User-named** | `category_id` | Self-FK `parent_category_id` -> `CATEGORIES` (5 top-level categories in seed data) |
| 6 | `SUPPLIERS` | Companion | `supplier_id` | 5 suppliers; `TechNova Distributors` exceeds 50,000 in sales (`Q22`) |
| 7 | `PRODUCTS` | **User-named** | `product_id` | `category_id` -> `CATEGORIES`, `supplier_id` -> `SUPPLIERS`; composite index `(category_id, unit_price)` |
| 8 | `WAREHOUSES` | Companion | `warehouse_id` | 3 fulfillment hubs (`West Hub`, `South Hub`, `North Hub`) |
| 9 | `INVENTORY` | Companion | `inventory_id` | Unique `(warehouse_id, product_id)`; tracks `quantity_on_hand` & `reorder_level` |

### 1.3 Orders, Discounts, Payments & Fulfillment (9 Tables)
| # | Table | Group | Primary Key | Key Foreign Keys / Notes |
|---|---|---|---|---|
| 10 | `PROMOTIONS` | **User-named** | `promotion_id` | Campaign-level `PERCENT` or `FIXED` discounts (`MONSOON20` is inactive/unused) |
| 11 | `COUPONS` | Companion | `coupon_id` | Coupon definitions with `discount_amount` and `min_order_amount` |
| 12 | `CUSTOMERCOUPONS` | Companion | `customer_coupon_id` | Junction `CUSTOMERS` <-> `COUPONS` with `is_redeemed` & `redeemed_date` |
| 13 | `ORDERS` | **User-named** | `order_id` | `customer_id` NULLable (Order 20 guest row for `NOT IN` NULL trap); composite index `(customer_id, order_date)` |
| 14 | `ORDERDETAILS` | **User-named** | `order_detail_id` | Junction `ORDERS` <-> `PRODUCTS`; unique `(order_id, product_id)` |
| 15 | `ORDERPROMOTION` | **User-named** | `order_promotion_id` | Junction `ORDERS` <-> `PROMOTIONS`; records `discount_applied` |
| 16 | `PAYMENTS` | **User-named** | `payment_id` | `order_id` -> `ORDERS`; supports multiple attempts per order (`Failed`/`Pending`/`Completed`/`Refunded`) |
| 17 | `SHIPPERS` | **User-named** | `shipper_id` | Carrier directory (`BlueDart Express`, `Delhivery Air`, `SwiftPost Cargo`) |
| 18 | `SHIPMENTS` | Companion | `shipment_id` | `order_id` -> `ORDERS`, `shipper_id` -> `SHIPPERS`, `warehouse_id` -> `WAREHOUSES` |

### 1.4 Pre-Purchase, Post-Purchase & Audit (7 Tables)
| # | Table | Group | Primary Key | Key Foreign Keys / Notes |
|---|---|---|---|---|
| 19 | `CART` | **User-named** | `cart_id` | `customer_id` -> `CUSTOMERS`; `cart_status`: `Active`, `Abandoned`, `Converted` |
| 20 | `CARTITEMS` | **User-named** | `cart_item_id` | `cart_id` -> `CART`, `product_id` -> `PRODUCTS`; unique `(cart_id, product_id)` |
| 21 | `WISHLIST` | **User-named** | `wishlist_id` | Unique `(customer_id, product_id)` |
| 22 | `REVIEW` | **User-named** | `review_id` | `product_id` -> `PRODUCTS`, `customer_id` -> `CUSTOMERS`; `rating` CHECK 1–5 |
| 23 | `RETURNS` | Companion | `return_id` | `order_id` -> `ORDERS`, `product_id` -> `PRODUCTS`; tracks return status & reason |
| 24 | `REFUNDS` | Companion | `refund_id` | `return_id` -> `RETURNS`, `payment_id` -> `PAYMENTS`; tracks refund amount & method |
| 25 | `AUDITLOGS` | Companion | `log_id` | Standalone JSON change-history table (`table_name`, `record_id`, `old_value`, `new_value`) |

---

## 2. Mermaid ER Diagram (All 25 Tables)

```mermaid
erDiagram
    DEPARTMENTS ||--o{ EMPLOYEES : "has"
    EMPLOYEES |o--o{ EMPLOYEES : "manages"
    CUSTOMERS ||--o{ ADDRESSES : "has"
    CUSTOMERS ||--o{ ORDERS : "places"
    ADDRESSES ||--o{ ORDERS : "ships_to"
    EMPLOYEES |o--o{ ORDERS : "handles"
    CATEGORIES |o--o{ CATEGORIES : "parent_of"
    CATEGORIES ||--o{ PRODUCTS : "contains"
    SUPPLIERS ||--o{ PRODUCTS : "supplies"
    WAREHOUSES ||--o{ INVENTORY : "stores"
    PRODUCTS ||--o{ INVENTORY : "stocked_as"
    CUSTOMERS ||--o{ CUSTOMERCOUPONS : "receives"
    COUPONS ||--o{ CUSTOMERCOUPONS : "assigned_via"
    ORDERS ||--o{ ORDERDETAILS : "contains"
    PRODUCTS ||--o{ ORDERDETAILS : "sold_in"
    ORDERS ||--o{ ORDERPROMOTION : "applies"
    PROMOTIONS ||--o{ ORDERPROMOTION : "used_in"
    ORDERS ||--o{ PAYMENTS : "paid_by"
    ORDERS ||--o{ SHIPMENTS : "fulfilled_by"
    SHIPPERS ||--o{ SHIPMENTS : "delivers"
    WAREHOUSES ||--o{ SHIPMENTS : "dispatches"
    CUSTOMERS ||--o{ CART : "owns"
    CART ||--o{ CARTITEMS : "holds"
    PRODUCTS ||--o{ CARTITEMS : "added_to"
    CUSTOMERS ||--o{ WISHLIST : "saves"
    PRODUCTS ||--o{ WISHLIST : "saved_in"
    CUSTOMERS ||--o{ REVIEW : "writes"
    PRODUCTS ||--o{ REVIEW : "receives"
    ORDERS ||--o{ RETURNS : "initiates"
    PRODUCTS ||--o{ RETURNS : "returned_in"
    RETURNS ||--o{ REFUNDS : "triggers"
    PAYMENTS ||--o{ REFUNDS : "refunded_from"

    DEPARTMENTS {
        int department_id PK
        varchar department_name
    }
    EMPLOYEES {
        int employee_id PK
        int department_id FK
        int manager_id FK
        decimal salary
    }
    CUSTOMERS {
        int customer_id PK
        varchar email
        varchar loyalty_tier
    }
    ADDRESSES {
        int address_id PK
        int customer_id FK
        varchar city
    }
    CATEGORIES {
        int category_id PK
        varchar category_name
        int parent_category_id FK
    }
    SUPPLIERS {
        int supplier_id PK
        varchar supplier_name
    }
    PRODUCTS {
        int product_id PK
        int category_id FK
        int supplier_id FK
        decimal unit_price
    }
    WAREHOUSES {
        int warehouse_id PK
        varchar warehouse_name
    }
    INVENTORY {
        int inventory_id PK
        int warehouse_id FK
        int product_id FK
        int quantity_on_hand
        int reorder_level
    }
    PROMOTIONS {
        int promotion_id PK
        varchar promo_code
        decimal discount_value
    }
    COUPONS {
        int coupon_id PK
        varchar coupon_code
        decimal discount_amount
    }
    CUSTOMERCOUPONS {
        int customer_coupon_id PK
        int customer_id FK
        int coupon_id FK
        tinyint is_redeemed
    }
    ORDERS {
        int order_id PK
        int customer_id FK
        int shipping_address_id FK
        int handled_by_employee_id FK
        datetime order_date
        decimal total_amount
    }
    ORDERDETAILS {
        int order_detail_id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal line_total
    }
    ORDERPROMOTION {
        int order_promotion_id PK
        int order_id FK
        int promotion_id FK
        decimal discount_applied
    }
    PAYMENTS {
        int payment_id PK
        int order_id FK
        varchar payment_status
        decimal amount
    }
    SHIPPERS {
        int shipper_id PK
        varchar shipper_name
    }
    SHIPMENTS {
        int shipment_id PK
        int order_id FK
        int shipper_id FK
        int warehouse_id FK
        date promised_date
        date delivered_date
    }
    CART {
        int cart_id PK
        int customer_id FK
        varchar cart_status
    }
    CARTITEMS {
        int cart_item_id PK
        int cart_id FK
        int product_id FK
        int quantity
    }
    WISHLIST {
        int wishlist_id PK
        int customer_id FK
        int product_id FK
    }
    REVIEW {
        int review_id PK
        int product_id FK
        int customer_id FK
        tinyint rating
    }
    RETURNS {
        int return_id PK
        int order_id FK
        int product_id FK
        int quantity
    }
    REFUNDS {
        int refund_id PK
        int return_id FK
        int payment_id FK
        decimal refund_amount
    }
    AUDITLOGS {
        bigint log_id PK
        varchar table_name
        varchar record_id
        varchar action_type
        json old_value
        json new_value
    }
```

---

## 3. Seed Data & Built-in Interview Edge Cases

| Table | Rows | Built-in Edge Cases Exercised |
|---|---:|---|
| `DEPARTMENTS` | 5 | Engineering, Sales, Operations, Finance (1 employee), Support |
| `EMPLOYEES` | 13 | CEO (`manager_id IS NULL`), **2nd highest salary 3-way tie (`140000.00`)**, Sales highest salary tie (`Neha` & `Karan`), **2 employees earning > manager** (`Rohan > Priya`, `Meera > Dev`) |
| `CUSTOMERS` | 12 | **Duplicate emails** (`rahul.verma@example.com` x2, `neha.kapoor@example.com` x2), **3 never-ordered** (ids `6, 10, 11`), **2 tied max order count** (ids `1, 2` with 4 orders), **3 bought 2025-only** (ids `4, 5, 7`), **2 bought all 5 categories** (ids `1, 2`) |
| `ADDRESSES` | 14 | Multi-address customers (`Ankit`, `Priya`) across 7 cities |
| `CATEGORIES` | 5 | `Electronics`, `Home & Kitchen`, `Apparel`, `Books`, `Fitness` |
| `SUPPLIERS` | 5 | `TechNova Distributors` revenue = `107200.00` (> 50k) |
| `PRODUCTS` | 16 | **2 unordered products** (`Winter Trench Coat`, `Smart Rowing Machine`) |
| `WAREHOUSES` | 3 | `West Hub`, `South Hub`, `North Hub` |
| `INVENTORY` | 18 | **8 low-stock / out-of-stock rows** (`quantity_on_hand <= reorder_level`, including `0` for `Mechanical Keyboard`) |
| `PROMOTIONS` | 4 | 3 used promos + 1 unused inactive promo (`MONSOON20`) |
| `COUPONS` / `CUSTOMERCOUPONS` | 4 / 7 | 6 redeemed, 1 unredeemed (`Vikram`) |
| `ORDERS` | 20 | Aug 2025–Jun 2026 (11 months), **1 `NULL` `customer_id` guest row (`order_id = 20`)** for `NOT IN` trap, reconciled `total_amount = subtotal_amount - discount_amount + tax_amount` |
| `ORDERDETAILS` | 30 | Reconciles to the penny with `ORDERS.subtotal_amount` |
| `ORDERPROMOTION` | 5 | Applied discounts on orders `7, 10, 11, 13, 19` |
| `PAYMENTS` | 21 | `Completed` (18), `Failed` (1), `Pending` (1), `Refunded` (1); **2 underpaid orders** (`18` partial, `19` failed+pending) |
| `SHIPPERS` / `SHIPMENTS` | 3 / 18 | 6 late delivered (`delivered_date > promised_date`) + 1 `Delayed` in-transit (`order_id = 18`) |
| `CART` / `CARTITEMS` | 5 / 7 | 3 abandoned carts (`1, 2, 4`), 1 converted (`3`), 1 active (`5`) |
| `WISHLIST` | 6 | 5 wishlisted-not-bought + 1 already-bought (`Ankit` + `UltraBook Pro 14`) |
| `REVIEW` | 11 | 3 products with `>= 3` reviews (`UltraBook Pro 14`, `Espresso Maker`, `SQL Mastery Guide`), all avg `4.67` |
| `RETURNS` / `REFUNDS` | 4 / 4 | `Noise-Cancel Headphones` returned twice (`qty = 2`, `refund = 9000.00`) |
| `AUDITLOGS` | 5 | JSON `old_value`/`new_value` audit snapshots across 5 tables |

> **Revenue convention:** Most revenue/spend queries filter `o.order_status NOT IN ('Cancelled', 'Returned')`. On this seed dataset, gross valid `ORDERDETAILS.line_total` = **`172,150.00`**, valid discounts = **`5,680.00`**, and net valid `ORDERS.total_amount` = **`166,470.00`** across 19 non-returned orders (average order value = **`8,761.58`**).

---

## 4. Section A — Core 6 Interview Queries (`Q01`–`Q06`)

### `Q01` — Second Highest Salary (`EMPLOYEES`)

**Goal:** Return the 2nd highest *distinct* salary (returns `NULL` if fewer than 2 distinct salaries exist).

**Method 1 — Nested Subquery (works in all SQL dialects):**
```sql
SELECT MAX(salary) AS second_highest_salary
FROM EMPLOYEES
WHERE salary < (SELECT MAX(salary) FROM EMPLOYEES);
```

**Method 2 — `LIMIT 1 OFFSET 1` wrapped in `IFNULL` (MySQL idiom):**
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

**Method 3 — `DENSE_RANK()` Window Function (generalizes to *N*th highest):**
```sql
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
- **Edge cases:**
  - Always use `DISTINCT` with `LIMIT ... OFFSET 1` and `DENSE_RANK()` (not `RANK()` or `ROW_NUMBER()`) so salary ties don't break the 2nd-highest calculation.
  - Wrapping the `LIMIT` subquery inside `SELECT IFNULL((...), NULL)` guarantees a single `NULL` row instead of an empty result set when the table has only 1 distinct salary.

---

### `Q02` — Duplicate Emails (`CUSTOMERS`)

**Goal:** Find duplicate emails, inspect all duplicate rows, and safely remove extras keeping the lowest `customer_id`.

**1) Find duplicate email values:**
```sql
SELECT email, COUNT(*) AS occurrence_count
FROM CUSTOMERS
GROUP BY email
HAVING COUNT(*) > 1;
```

**2) Show full rows for all duplicates:**
```sql
SELECT c.*
FROM CUSTOMERS c
INNER JOIN (
    SELECT email
    FROM CUSTOMERS
    GROUP BY email
    HAVING COUNT(*) > 1
) dup ON dup.email = c.email
ORDER BY c.email, c.customer_id;
```

**3) Safe MySQL `DELETE` keeping the lowest `customer_id` (preview with `SELECT` first!):**
```sql
-- Note: MySQL raises Error 1093 if you DELETE FROM CUSTOMERS using a direct subquery on CUSTOMERS.
-- Safe self-join syntax (run only AFTER reassigning FK references in ORDERS/ADDRESSES/etc.):
DELETE c1
FROM CUSTOMERS c1
INNER JOIN CUSTOMERS c2
    ON c1.email = c2.email
   AND c1.customer_id > c2.customer_id;
```

- **Verified result:** `neha.kapoor@example.com` (count `2`: ids `5, 6`), `rahul.verma@example.com` (count `2`: ids `3, 4`).
- **Edge case:** Because `ADDRESSES`, `ORDERS`, `CART`, `WISHLIST`, `REVIEW`, and `CUSTOMERCOUPONS` have foreign keys pointing to `CUSTOMERS`, deleting `customer_id = 4` fails with a FK constraint error until child rows are merged/reassigned. Mention that in interviews!

---

### `Q03` — Customer Who Placed the Largest Number of Orders (`CUSTOMERS`, `ORDERS`)

**Goal:** Find the customer(s) with the highest order count.

**Method 1 — Fast `LIMIT 1` (single winner — NOT tie-safe):**
```sql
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
```

**Method 2 — Tie-safe `DENSE_RANK()` (preferred interview answer):**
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

- **Verified result (tie-safe):** `Ankit Sharma` (**4** orders) and `Priya Menon` (**4** orders).
- **Edge case:** `LIMIT 1` silently drops `Priya Menon`! Always ask the interviewer: *"If two customers tie, should I return all of them?"*

---

### `Q04` — Department Highest Salary (`DEPARTMENTS`, `EMPLOYEES`)

**Goal:** Return the highest-paid employee(s) in every department.

**Method 1 — Multi-column `IN` subquery:**
```sql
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
```

**Method 2 — `DENSE_RANK()` partitioned by department:**
```sql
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

- **Verified result (6 rows):** Engineering: `Aarav Mehta` (`180000`), Finance: `Siddharth Roy` (`125000`), Operations: `Meera Joshi` (`118000`), **Sales (tie!): `Karan Verma` & `Neha Sharma` (`140000`)**, Support: `Pooja Kulkarni` (`90000`).
- **Edge case:** If a department can have 0 employees, switch `INNER JOIN` to `LEFT JOIN` starting from `DEPARTMENTS` in Method 2.

---

### `Q05` — Customers Who Never Ordered (`CUSTOMERS`, `ORDERS`)

**Goal:** Find customers with zero rows in `ORDERS`.

**Method 1 — `LEFT JOIN ... IS NULL`:**
```sql
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
LEFT JOIN ORDERS o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
ORDER BY c.customer_id;
```

**Method 2 — `NOT EXISTS` (safest & cleanest optimizer plan):**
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

**Method 3 — Safe `NOT IN` (filtering out `NULL`!):**
```sql
-- TRAP (DO NOT USE): returns 0 ROWS here because order_id = 20 has customer_id IS NULL!
-- SELECT * FROM CUSTOMERS WHERE customer_id NOT IN (SELECT customer_id FROM ORDERS);

-- SAFE VERSION:
SELECT c.customer_id, c.first_name, c.last_name, c.email
FROM CUSTOMERS c
WHERE c.customer_id NOT IN (
    SELECT o.customer_id
    FROM ORDERS o
    WHERE o.customer_id IS NOT NULL
)
ORDER BY c.customer_id;
```

- **Verified result:** `Neha Kapoor` (`customer_id = 6`), `Meera Pillai` (`10`), `Vikram Singh` (`11`).
- **Why the `NOT IN` trap happens:** SQL uses three-valued logic (`TRUE`, `FALSE`, `UNKNOWN`). `x NOT IN (1, 2, NULL)` evaluates to `x <> 1 AND x <> 2 AND x <> NULL`, which is always `UNKNOWN`, so **zero rows** match!

---

### `Q06` — Customer Order Greater Than 5000 Name (`CUSTOMERS`, `ORDERS`)

> [!IMPORTANT]
> **Interview Ambiguity Alert ("Customer order greater than 5000 name"):**  
> This prompt is worded ambiguously in real interviews. Clarify out loud in 10 seconds whether the interviewer wants **(A) all customers whose cumulative spend > 5000**, **(B) only the single highest-spending customer > 5000**, or **(C) customers with at least one single order > 5000**.

**Variant (A) — All customers with total spend > 5000 (`HAVING SUM(...) > 5000`):**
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
*Verified result (5 rows):* `Ankit Sharma` (`62250.00`), `Priya Menon` (`56870.00`), `Divya Reddy` (`14000.00`), `Sana Khan` (`12700.00`), **`Rahul Verma` (`5700.00` — two small orders: `2900 + 2800`)**.

**Variant (B) — Only the highest spender > 5000 (`ORDER BY total_spent DESC LIMIT 1`):**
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
ORDER BY total_spent DESC
LIMIT 1;
```
*Verified result (1 row):* `Ankit Sharma` (`62250.00`). *(For tie-safety, swap `LIMIT 1` with `DENSE_RANK() OVER (ORDER BY SUM(o.total_amount) DESC) = 1`.)*

**Variant (C) — Customers with a *single* order > 5000 (`WHERE o.total_amount > 5000`):**
```sql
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
*Verified result (7 orders, 4 distinct customers):* `Priya` (`#8: 42200`, `#4: 8500`), `Ankit` (`#1: 41750`, `#10: 9800`, `#18: 6400`), `Sana` (`#15: 12700`), `Divya` (`#13: 10000`). **Notice `Rahul Verma` is excluded here!**

| Variant | Filter Clause | Rows Returned | Includes Rahul (`2900 + 2800`)? |
|---|---|---:|---|
| **(A)** Total spend > 5000 | `HAVING SUM(o.total_amount) > 5000` | 5 customers | **Yes** |
| **(B)** Top spender > 5000 | `HAVING ... ORDER BY ... DESC LIMIT 1` | 1 customer (`Ankit`) | No |
| **(C)** Single order > 5000 | `WHERE o.total_amount > 5000` | 7 orders / 4 customers | **No** |

---

## 5. Section B — 25-Table Multi-Join Queries (`Q07`–`Q24`)

### `Q07` — Category Revenue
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
- **Gotcha:** With a `LEFT JOIN`, putting the status filter only in `ON` still leaves `od.line_total` populated for returned order `#9` (`4500.00`)! Checking `CASE WHEN o.order_id IS NOT NULL THEN od.line_total ELSE 0 END` excludes returned orders while still preserving zero-sale categories.

---

### `Q08` — Unordered Products
```sql
SELECT p.product_id, p.sku, p.product_name, cat.category_name, p.unit_price
FROM PRODUCTS p
INNER JOIN CATEGORIES cat ON cat.category_id = p.category_id
LEFT JOIN ORDERDETAILS od ON od.product_id = p.product_id
WHERE od.order_detail_id IS NULL
ORDER BY p.product_id;
```
- **Verified result:** `Winter Trench Coat` (`product_id = 10`), `Smart Rowing Machine` (`16`).

---

### `Q09` — Best-Selling Product (by Units & Revenue)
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
- **Verified result:** By **units** = `Cork Yoga Mat` (**4 units**, `4800.00`). By **revenue** (`ORDER BY total_revenue DESC`) = `UltraBook Pro 14` (**2 units**, `84000.00`). Clarify which metric the interviewer means!

---

### `Q10` — City Average Order Value (AOV) using `ADDRESSES`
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
- **Edge case:** Join `ADDRESSES` on `o.shipping_address_id`, **not** `o.customer_id` — joining on `customer_id` duplicates rows for customers with both `Home` and `Work` addresses!

---

### `Q11` — Employees Earning More Than Their Manager (Self-Join)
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
- **Edge case:** `INNER JOIN` automatically excludes the CEO (`manager_id IS NULL`). Use `LEFT JOIN` only when you need to display the CEO too.

---

### `Q12` — Payment Status Summary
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

---

### `Q13` — Underpaid Orders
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
  - `order_id = 18`: total `6400.00`, completed paid `4000.00`, **due `2400.00`** (partial payment)
  - `order_id = 19`: total `4000.00`, completed paid `0.00`, **due `4000.00`** (`Failed` + `Pending` attempts only)

---

### `Q14` — Promotion Discount & Revenue (`PROMOTIONS`, `ORDERPROMOTION`)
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
- **Verified result:** `FLAT500` (`3` uses, `1500.00` discount, `18500.00` revenue), `TECH15` (`1`, `1000.00`, `10000.00`), `NEWYEAR26` (`1`, `430.00`, `3870.00`), `MONSOON20` (`0`, `0.00`, `0.00`).
- **Edge case:** If an order ever stacks 2+ promotions, `SUM(o.total_amount)` counts that order under each promotion. Note that for finance reconciliation, you'd apportion or de-duplicate per order.

---

### `Q15` — Abandoned Cart Value (`CART`, `CARTITEMS`)
```sql
SELECT
    ca.cart_id,
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    SUM(ci.quantity) AS total_items,
    SUM(ci.quantity * p.unit_price) AS abandoned_cart_value
FROM CART ca
INNER JOIN CUSTOMERS c ON c.customer_id = ca.customer_id
INNER JOIN CARTITEMS ci ON ci.cart_id = ca.cart_id
INNER JOIN PRODUCTS p ON p.product_id = ci.product_id
WHERE ca.cart_status = 'Abandoned'
GROUP BY ca.cart_id, c.customer_id, c.first_name, c.last_name
ORDER BY abandoned_cart_value DESC;
```
- **Verified result:** `cart_id = 1` (`Vikram Singh`: `30400.00`), `cart_id = 2` (`Meera Pillai`: `7700.00`), `cart_id = 4` (`Kabir Joshi`: `5500.00`).

---

### `Q16` — Wishlisted But Not Bought (`WISHLIST`)
```sql
SELECT
    w.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    p.product_id,
    p.product_name,
    p.unit_price,
    w.added_at
FROM WISHLIST w
INNER JOIN CUSTOMERS c ON c.customer_id = w.customer_id
INNER JOIN PRODUCTS p ON p.product_id = w.product_id
WHERE NOT EXISTS (
    SELECT 1
    FROM ORDERS o
    INNER JOIN ORDERDETAILS od ON od.order_id = o.order_id
    WHERE o.customer_id = w.customer_id
      AND od.product_id = w.product_id
      AND o.order_status NOT IN ('Cancelled', 'Returned')
)
ORDER BY w.customer_id, p.product_id;
```
- **Verified result (5 rows):** `Ankit -> Smart Rowing Machine`, `Priya -> Winter Trench Coat`, `Kabir -> Espresso Maker`, `Meera -> Smart Rowing Machine`, `Vikram -> UltraBook Pro 14`.
- **Correctly excluded:** `Ankit -> UltraBook Pro 14` (he bought it in `order_id = 1`!).

---

### `Q17` — Top-Rated Products with >= 3 Reviews (`REVIEW`)
```sql
SELECT
    p.product_id,
    p.product_name,
    COUNT(r.review_id) AS review_count,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM PRODUCTS p
INNER JOIN REVIEW r ON r.product_id = p.product_id
GROUP BY p.product_id, p.product_name
HAVING COUNT(r.review_id) >= 3
ORDER BY avg_rating DESC, review_count DESC, p.product_name ASC;
```
- **Verified result (3-way tie):** `Espresso Maker` (`3`, `4.67`), `SQL Mastery Guide` (`3`, `4.67`), `UltraBook Pro 14` (`3`, `4.67`).
- **Edge case:** Deterministic tie-break (`p.product_name ASC`) avoids random order when averages and counts tie.

---

### `Q18` — Shipper Late Deliveries (`SHIPPERS`, `SHIPMENTS`)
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
- **Verified result:** `SwiftPost Cargo` (`5` total, `3` late delivered, `1` currently delayed), `Delhivery Air` (`6` total, `2` late delivered), `BlueDart Express` (`7` total, `1` late delivered).

---

### `Q19` — Low Stock Across Warehouses (`INVENTORY`, `WAREHOUSES`)
```sql
SELECT
    w.warehouse_name,
    w.city,
    p.sku,
    p.product_name,
    i.quantity_on_hand,
    i.reorder_level,
    i.reorder_level - i.quantity_on_hand AS units_below_reorder
FROM INVENTORY i
INNER JOIN WAREHOUSES w ON w.warehouse_id = i.warehouse_id
INNER JOIN PRODUCTS p ON p.product_id = i.product_id
WHERE i.quantity_on_hand <= i.reorder_level
ORDER BY i.quantity_on_hand ASC, units_below_reorder DESC;
```
- **Verified result (8 rows):** Worst is `North Hub` / `Mechanical Keyboard` (`0` on hand vs `12` reorder level). Also catches `Smart Rowing Machine` sitting *at* reorder level (`5 <= 5`).

---

### `Q20` — 5-Table Order Invoice (`CUSTOMERS`, `ORDERS`, `ORDERDETAILS`, `PRODUCTS`, `PAYMENTS`)
```sql
-- Aggregating PAYMENTS in a CTE prevents line-item row multiplication when an order has 2+ payment rows (e.g. order_id = 19)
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
- **Tip:** `LEFT JOIN CUSTOMERS` ensures guest order `#20` (`customer_id IS NULL`) doesn't vanish if queried without `WHERE o.order_id = 1`.

---

### `Q21` — Most-Returned Products & Refunds (`RETURNS`, `REFUNDS`)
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

---

### `Q22` — Suppliers Generating Over 50,000 Revenue (`SUPPLIERS`)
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

---

### `Q23` — Coupon Users with Above-AOV Spending (`COUPONS`, `CUSTOMERCOUPONS`)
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
- **Verified result (global AOV = `8761.58`):** `Ankit Sharma` (`VIP1000`, avg `15562.50`), `Priya Menon` (`VIP1000`, avg `14217.50`), `Sana Khan` (`SAVE300`, avg `12700.00`).

---

### `Q24` — Customers Who Bought From EVERY Category (Relational Division)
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
- **Verified result (2 rows):** `Ankit Sharma` (`5` categories), `Priya Menon` (`5` categories).
- **Edge case:** Using `COUNT(DISTINCT p.category_id)` is crucial — buying 5 items in `Electronics` alone gives `COUNT(*) = 5` but `COUNT(DISTINCT category_id) = 1`.

---

## 6. Section C — Window Functions & Comparisons (`Q25`–`Q32`)

### `Q25` — Top 3 Products per Category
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

---

### `Q26` — Customers Whose Total Spend > Average Customer Spend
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
- **Verified result (avg customer spend = `18396.67`):** `Ankit Sharma` (`62250.00`), `Priya Menon` (`56870.00`).

---

### `Q27` — Running Cumulative Monthly Revenue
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
- **Verified result:** Starts `2025-08` (`45950.00` -> `45950.00`), ends `2026-06` (`4900.00` -> **`166470.00`**).
- **Tip:** Explicitly writing `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` prevents subtle `RANGE` frame behavior if duplicate sort keys ever exist.

---

### `Q28` — Month-over-Month (MoM) Revenue Growth with `LAG()`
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
- **Edge case:** First month (`2025-08`) returns `NULL` for `prev_month_rev` and `mom_growth_pct`. Always wrap denominator in `NULLIF(..., 0)` to avoid division-by-zero errors.

---

### `Q29` — Second Most Recent Order per Customer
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
- **Verified result (6 rows):** Customers with only 1 order (`4, 7, 12`) are naturally excluded. Adding `o.order_id DESC` breaks same-timestamp ties deterministically.

---

### `Q30` — Days Gap Between Consecutive Orders per Customer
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
- **MySQL 8.0 note:** `DATEDIFF(later_date, earlier_date)` returns positive days (e.g. `Ankit`'s gap between `2025-08-15` and `2025-12-22` = **`129` days**). First order per customer returns `NULL`.

---

### `Q31` — Customers Who Bought in 2025 But NOT 2026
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
- **Verified result (3 rows):** `Rahul Verma` (`id = 4`), `Neha Kapoor` (`id = 5`), `Arjun Nair` (`id = 7`).
- **Performance tip:** Using half-open date ranges (`>= '2025-01-01' AND < '2026-01-01'`) is **SARGable** — unlike wrapping `order_date` in `YEAR(order_date)`, it allows MySQL to use indexes!

---

### `Q32` — Employees Earning More Than Their Department Average Salary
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
- **Verified result:** Engineering (`Aarav`, `Rohan`, `Priya` > `129000.00`), Sales (`Neha`, `Karan` > `125000.00`), Operations (`Meera` > `114000.00`), Support (`Pooja` > `77500.00`). `Finance` has only `Siddharth` (`125000 = avg`), so strictly `>` excludes him.

---

## 7. Section D — Rapid-Fire MySQL Theory Cheatsheet

### 7.1 SQL Logical Execution Order
> Written order ≠ Execution order!
1. `FROM` / `JOIN` (build working dataset, apply `ON`)
2. `WHERE` (filter individual rows — **cannot** use column aliases or aggregates)
3. `GROUP BY` (collapse rows into groups)
4. `HAVING` (filter groups — **can** use aggregates)
5. Window functions (`OVER (...)`)
6. `SELECT` (evaluate expressions & assign aliases)
7. `DISTINCT` (deduplicate output rows)
8. `ORDER BY` (sort — **can** use `SELECT` aliases)
9. `LIMIT` / `OFFSET` (truncate output)

### 7.2 `WHERE` vs `HAVING`
| Feature | `WHERE` | `HAVING` |
|---|---|---|
| Filters | Individual rows *before* grouping | Aggregated groups *after* `GROUP BY` |
| Aggregate functions (`SUM`, `COUNT`, `AVG`) | ❌ Not allowed | ✅ Allowed |
| Works without `GROUP BY`? | ✅ Yes | ⚠️ Technically yes (treats whole result as 1 group) |
| Performance tip | Filter early in `WHERE` to shrink rows before grouping | Keep only aggregate conditions in `HAVING` |

### 7.3 `ROW_NUMBER()` vs `RANK()` vs `DENSE_RANK()`
For salaries `[180000, 140000, 140000, 130000]`:
| Salary | `ROW_NUMBER()` | `RANK()` | `DENSE_RANK()` |
|---:|---:|---:|---:|
| `180000` | `1` | `1` | `1` |
| `140000` | `2` | `2` | `2` |
| `140000` | `3` | `2` | `2` |
| `130000` | `4` | **`4`** (skips 3!) | **`3`** (no gap!) |

### 7.4 `DELETE` vs `TRUNCATE` vs `DROP`
| Command | Type | Removes | Rollbackable? | Resets `AUTO_INCREMENT`? | Fires `DELETE` Triggers? |
|---|---|---|---|---|---|
| `DELETE` | DML | Matching rows (`WHERE`) | ✅ Yes (in transaction) | ❌ No | ✅ Yes |
| `TRUNCATE` | DDL | All rows (keeps structure) | ❌ Implicit commit in MySQL | ✅ Yes | ❌ No |
| `DROP` | DDL | Table + data + indexes + schema | ❌ Implicit commit | N/A | ❌ No |

### 7.5 `UNION` vs `UNION ALL`
- **`UNION`**: Removes duplicates (triggers an internal sort/hash -> **slower**).
- **`UNION ALL`**: Keeps all rows including duplicates (**faster** — prefer by default when sets are disjoint!).
- Both require the **same number of columns** and compatible data types.

### 7.6 `CHAR` vs `VARCHAR`
| Type | Storage | Best For |
|---|---|---|
| `CHAR(n)` | Fixed length (padded with spaces) | Fixed-size codes (`country_code`, `MD5` hash, `YN` flags) |
| `VARCHAR(n)` | Variable length + 1–2 byte length prefix | Emails, names, descriptions, variable strings |

### 7.7 Leftmost Prefix Index Rule (Composite B-Tree Indexes)
Our schema includes `INDEX idx_orders_cust_date (customer_id, order_date)` on `ORDERS`:
- ✅ `WHERE customer_id = 1` — **uses index**
- ✅ `WHERE customer_id = 1 AND order_date >= '2026-01-01'` — **uses both columns**
- ✅ `WHERE customer_id = 1 ORDER BY order_date DESC` — **uses index for filter + sort**
- ❌ `WHERE order_date >= '2026-01-01'` — **cannot use this index** (missing leftmost column `customer_id`!)
- Range condition caveat: once a column uses a range (`>`, `<`, `BETWEEN`), MySQL stops using subsequent columns in the index for lookups.

### 7.8 Reading `EXPLAIN` Output
Prefix any query with `EXPLAIN` (or `EXPLAIN ANALYZE` in MySQL 8.0.18+):
- **`type`** (best -> worst): `const` -> `eq_ref` -> `ref` -> `range` -> `index` -> **`ALL` (full table scan ⚠️)**
- **`key`**: Which index MySQL actually chose (`NULL` means none used).
- **`rows`**: Estimated rows examined (lower is better).
- **`Extra`**:
  - ✅ `Using index` — **covering index** (satisfied purely from index, no table lookup!).
  - ⚠️ `Using filesort` — extra sort pass (may need composite index matching `ORDER BY`).
  - ⚠️ `Using temporary` — temporary table created (often `GROUP BY`/`DISTINCT` mismatch).

### 7.9 Normalization (`1NF` -> `3NF`)
- **`1NF` (Atomic values):** No repeating groups or comma-separated lists in a column. *(e.g. `ORDERDETAILS` stores one row per product, never `"laptop,mouse"` in `ORDERS`.)*
- **`2NF` (No partial dependencies):** In `1NF`, and every non-key attribute depends on the **entire** composite PK. *(e.g. `product_name` lives in `PRODUCTS`, not repeated in `ORDERDETAILS`.)*
- **`3NF` (No transitive dependencies):** In `2NF`, and no non-key attribute depends on another non-key attribute. *(e.g. `department_name` & `location` live in `DEPARTMENTS`, not in `EMPLOYEES`.)*
- **Intentional denormalization note:** `ORDERDETAILS.unit_price` duplicates `PRODUCTS.unit_price` *at purchase time* intentionally so future price changes don't rewrite historical invoices!

### 7.10 `ACID` Properties (E-Commerce Checkout Example)
- **Atomicity:** All-or-nothing. Placing an order inserts `ORDERS`, `ORDERDETAILS`, `PAYMENTS`, and decrements `INVENTORY` — if payment fails, `ROLLBACK` undoes everything.
- **Consistency:** Transactions move the DB from one valid state to another (FKs, `CHECK (quantity_on_hand >= 0)`, reconciled totals).
- **Isolation:** Concurrent checkouts don't oversell the last `Mechanical Keyboard` (InnoDB MVCC + row locks / `SELECT ... FOR UPDATE`).
- **Durability:** Once `COMMIT` succeeds, changes survive a crash via InnoDB redo log.

### 7.11 `AUDITLOGS` Usage Note
`AUDITLOGS` stores immutable change records using MySQL 8.0's native `JSON` columns (`old_value`, `new_value`).
- **How it's populated:** Either from application middleware (so you have real `changed_by` user IDs) or `AFTER INSERT / UPDATE / DELETE` triggers.
- **Querying JSON fields in MySQL 8.0:**
  ```sql
  SELECT
      log_id,
      table_name,
      record_id,
      old_value->>'$.salary' AS old_salary,
      new_value->>'$.salary' AS new_salary,
      changed_by,
      changed_at
  FROM AUDITLOGS
  WHERE table_name = 'EMPLOYEES'
    AND action_type = 'UPDATE'
  ORDER BY changed_at DESC;
  ```
- **Production tip:** `AUDITLOGS` grows fastest — partition by month (`changed_at`), archive cold rows, and keep `idx_audit_table_time (table_name, changed_at)` for fast incident lookups.
