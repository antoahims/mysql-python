# Day 5 Guide — Rapid-Fire MySQL Theory Cheatsheet (Section D)

> **Interview Goal:** Answer every item below out loud in **under 60 seconds** with one crisp example from our 25-table e-commerce schema.

---

## 1. SQL Logical Execution Order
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

---

## 2. `WHERE` vs `HAVING`

| Feature | `WHERE` | `HAVING` |
|---|---|---|
| Filters | Individual rows *before* grouping | Aggregated groups *after* `GROUP BY` |
| Aggregate functions (`SUM`, `COUNT`, `AVG`) | ❌ Not allowed | ✅ Allowed |
| Works without `GROUP BY`? | ✅ Yes | ⚠️ Technically yes (treats whole result as 1 group) |
| Performance tip | Filter early in `WHERE` to shrink rows before grouping | Keep only aggregate conditions in `HAVING` |

---

## 3. `ROW_NUMBER()` vs `RANK()` vs `DENSE_RANK()`

For salaries `[180000, 140000, 140000, 130000]`:

| Salary | `ROW_NUMBER()` | `RANK()` | `DENSE_RANK()` |
|---:|---:|---:|---:|
| `180000` | `1` | `1` | `1` |
| `140000` | `2` | `2` | `2` |
| `140000` | `3` | `2` | `2` |
| `130000` | `4` | **`4`** (skips 3!) | **`3`** (no gap!) |

---

## 4. `DELETE` vs `TRUNCATE` vs `DROP`

| Command | Type | Removes | Rollbackable? | Resets `AUTO_INCREMENT`? | Fires `DELETE` Triggers? |
|---|---|---|---|---|---|
| `DELETE` | DML | Matching rows (`WHERE`) | ✅ Yes (in transaction) | ❌ No | ✅ Yes |
| `TRUNCATE` | DDL | All rows (keeps structure) | ❌ Implicit commit in MySQL | ✅ Yes | ❌ No |
| `DROP` | DDL | Table + data + indexes + schema | ❌ Implicit commit | N/A | ❌ No |

---

## 5. `UNION` vs `UNION ALL`

- **`UNION`** — Removes duplicates (triggers internal sort/hash → **slower**).
- **`UNION ALL`** — Keeps all rows including duplicates (**faster** — prefer by default when sets are disjoint!).
- Both require the **same number of columns** and compatible data types.

---

## 6. `CHAR` vs `VARCHAR`

| Type | Storage | Best For |
|---|---|---|
| `CHAR(n)` | Fixed length (padded with spaces) | Fixed-size codes (`country_code`, `MD5` hash, `YN` flags) |
| `VARCHAR(n)` | Variable length + 1–2 byte length prefix | Emails, names, descriptions, variable strings |

---

## 7. Leftmost Prefix Index Rule (Composite B-Tree Indexes)

Our schema includes `INDEX idx_orders_cust_date (customer_id, order_date)` on `ORDERS`:
- ✅ `WHERE customer_id = 1` — **uses index**
- ✅ `WHERE customer_id = 1 AND order_date >= '2026-01-01'` — **uses both columns**
- ✅ `WHERE customer_id = 1 ORDER BY order_date DESC` — **uses index for filter + sort**
- ❌ `WHERE order_date >= '2026-01-01'` — **cannot use this index** (missing leftmost column `customer_id`!)
- Range caveat: once a column uses a range (`>`, `<`, `BETWEEN`), MySQL stops using subsequent columns in the index for lookups.

---

## 8. Reading `EXPLAIN` Output

Prefix any query with `EXPLAIN` (or `EXPLAIN ANALYZE` in MySQL 8.0.18+):
- **`type`** (best → worst): `const` → `eq_ref` → `ref` → `range` → `index` → **`ALL` (full table scan ⚠️)**
- **`key`**: Which index MySQL actually chose (`NULL` = none used).
- **`rows`**: Estimated rows examined (lower is better).
- **`Extra`**:
  - ✅ `Using index` — **covering index** (answered purely from index, no table lookup!).
  - ⚠️ `Using filesort` — extra sort pass (may need composite index matching `ORDER BY`).
  - ⚠️ `Using temporary` — temporary table created (often `GROUP BY`/`DISTINCT` mismatch).

---

## 9. Normalization (`1NF` → `3NF`)

- **`1NF` (Atomic values):** No repeating groups or comma-separated lists in a column *(e.g. `ORDERDETAILS` has 1 row per product, never `"laptop,mouse"` in `ORDERS`).*
- **`2NF` (No partial dependencies):** In `1NF`, and every non-key attribute depends on the **entire** composite PK *(e.g. `product_name` lives in `PRODUCTS`, not repeated in `ORDERDETAILS`).*
- **`3NF` (No transitive dependencies):** In `2NF`, and no non-key attribute depends on another non-key attribute *(e.g. `department_name` lives in `DEPARTMENTS`, not in `EMPLOYEES`).*
- **Smart denormalization:** `ORDERDETAILS.unit_price` copies `PRODUCTS.unit_price` *at purchase time* so future price changes don't rewrite past invoices!

---

## 10. `ACID` Properties (E-Commerce Checkout Example)

- **Atomicity:** All-or-nothing. Checkout inserts `ORDERS`, `ORDERDETAILS`, `PAYMENTS`, and decrements `INVENTORY` — if payment fails, `ROLLBACK` undoes everything.
- **Consistency:** Transactions move the DB between valid states (FKs, `CHECK (quantity_on_hand >= 0)`, reconciled totals).
- **Isolation:** Concurrent checkouts can't oversell the last `Mechanical Keyboard` (InnoDB MVCC + row locks / `SELECT ... FOR UPDATE`).
- **Durability:** Once `COMMIT` succeeds, changes survive a crash via InnoDB redo log.

> **Quick `AUDITLOGS` check:** Native MySQL 8.0 `JSON` columns (`old_value`, `new_value`) queried via `old_value->>'$.salary'`. Partition by month (`changed_at`) in production!
