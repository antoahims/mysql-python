# Day 5 Practice — Remaining 25-Table Queries (`Q14`–`Q19` + `AUDITLOGS`)

> **How to use:** Attempt every query **before** expanding **Show Answer**. Completing these 6 queries plus `AUDITLOGS` means you have touched **all 25 tables** in the schema!

---

## `Q14` — Promotion Discount & Revenue (`PROMOTIONS`, `ORDERPROMOTION`)

**Prompt:** List **every** promotion (including unused ones) with number of orders used, total discount given, and valid revenue from orders using that promotion.

<details>
<summary>Show Answer (`Q14`)</summary>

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

- **Verified result:** `FLAT500` (`3` uses, `1500.00` discount, `18500.00` revenue), `TECH15` (`1`, `1000.00`, `10000.00`), `NEWYEAR26` (`1`, `430.00`, `3870.00`), **`MONSOON20` (`0`, `0.00`, `0.00`)**.
- **Edge case:** If an order stacks 2+ promotions, `SUM(o.total_amount)` counts that order under each promo — mention deduplication/apportionment in finance interviews!

</details>

---

## `Q15` — Abandoned Cart Value (`CART`, `CARTITEMS`)

**Prompt:** Find all carts with status `'Abandoned'`, showing customer name, total items in cart, and total cart value (`quantity * unit_price`), sorted highest value first.

<details>
<summary>Show Answer (`Q15`)</summary>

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

</details>

---

## `Q16` — Wishlisted But Not Bought (`WISHLIST`)

**Prompt:** Return customer + product pairs that sit in `WISHLIST` where the customer has **never** bought that product in a valid (non-cancelled, non-returned) order.

<details>
<summary>Show Answer (`Q16`)</summary>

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
- **Correctly excluded:** `Ankit -> UltraBook Pro 14` (he bought it in `order_id = 1`).

</details>

---

## `Q17` — Top-Rated Products with `>= 3` Reviews (`REVIEW`)

**Prompt:** Find products with at least **3 reviews**, showing review count and average rating (2 decimals), sorted deterministically.

<details>
<summary>Show Answer (`Q17`)</summary>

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
- **Tip:** Adding `p.product_name ASC` keeps output order deterministic on ties.

</details>

---

## `Q18` — Shipper Late Deliveries (`SHIPPERS`, `SHIPMENTS`)

**Prompt:** For every shipper, compute total shipments, count of late delivered shipments (`delivered_date > promised_date`), count of currently delayed in-transit shipments, and **late delivery %** among delivered shipments (guard against divide-by-zero!).

<details>
<summary>Show Answer (`Q18`)</summary>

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

</details>

---

## `Q19` — Low Stock Across Warehouses (`INVENTORY`, `WAREHOUSES`)

**Prompt:** List every warehouse-product entry where `quantity_on_hand <= reorder_level`, showing units below reorder level, ordered most urgent first (`quantity_on_hand ASC`).

<details>
<summary>Show Answer (`Q19`)</summary>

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

- **Verified result (8 rows):** Most urgent is `North Hub` / `Mechanical Keyboard` (`0` on hand vs `12` reorder). Also catches `Smart Rowing Machine` right at threshold (`5 <= 5`).

</details>

---

## Bonus Table #25 — `AUDITLOGS` JSON Note

`AUDITLOGS` records immutable change history using MySQL 8.0 native `JSON` columns (`old_value`, `new_value`).
- **How it's populated:** Application middleware (captures real `changed_by` user IDs) or `AFTER INSERT / UPDATE / DELETE` triggers.
- **Sample JSON query (`->>` extracts unquoted text):**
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
- **Production tip:** `AUDITLOGS` grows fastest — partition by month (`changed_at`), archive cold rows, and index `(table_name, changed_at)` for fast incident lookups.
