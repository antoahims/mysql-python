# 25-Table E-Commerce Schema Map & ER Diagram

Everything in Days 1–5 runs on **exact 25 tables** from [01_schema_25tables.sql](./01_schema_25tables.sql): **14 user-named tables** + **11 companion tables**.

---

## 1. The 25 Tables Grouped Simply

### Group 1 — People & Organization (4 tables)
| Table | Type | PK | Connects To |
|---|---|---|---|
| `DEPARTMENTS` | Companion | `department_id` | 5 departments (`Engineering`, `Sales`, `Operations`, `Finance`, `Support`) |
| `EMPLOYEES` | **User-named** | `employee_id` | `department_id` → `DEPARTMENTS`; self-FK `manager_id` → `EMPLOYEES` (`NULL` for CEO) |
| `CUSTOMERS` | **User-named** | `customer_id` | `email` is intentionally **not UNIQUE** (for `Q02` duplicates) |
| `ADDRESSES` | Companion | `address_id` | `customer_id` → `CUSTOMERS` (customers can have `Home` & `Work` rows) |

### Group 2 — Catalog & Supply Chain (5 tables)
| Table | Type | PK | Connects To |
|---|---|---|---|
| `CATEGORIES` | **User-named** | `category_id` | Self-FK `parent_category_id` → `CATEGORIES` (5 categories) |
| `SUPPLIERS` | Companion | `supplier_id` | 5 suppliers (`TechNova Distributors` > 50,000 revenue) |
| `PRODUCTS` | **User-named** | `product_id` | `category_id` → `CATEGORIES`, `supplier_id` → `SUPPLIERS` |
| `WAREHOUSES` | Companion | `warehouse_id` | 3 hubs (`West Hub`, `South Hub`, `North Hub`) |
| `INVENTORY` | Companion | `inventory_id` | `warehouse_id` → `WAREHOUSES`, `product_id` → `PRODUCTS` (unique pair) |

### Group 3 — Orders, Discounts, Payments & Shipping (9 tables)
| Table | Type | PK | Connects To |
|---|---|---|---|
| `PROMOTIONS` | **User-named** | `promotion_id` | Campaign codes (`NEWYEAR26`, `FLAT500`, `TECH15`, unused `MONSOON20`) |
| `COUPONS` | Companion | `coupon_id` | Coupon definitions (`discount_amount`, `min_order_amount`) |
| `CUSTOMERCOUPONS` | Companion | `customer_coupon_id` | `customer_id` → `CUSTOMERS`, `coupon_id` → `COUPONS` |
| `ORDERS` | **User-named** | `order_id` | `customer_id` → `CUSTOMERS` (**NULLable!**), `shipping_address_id` → `ADDRESSES`, `handled_by_employee_id` → `EMPLOYEES` |
| `ORDERDETAILS` | **User-named** | `order_detail_id` | `order_id` → `ORDERS`, `product_id` → `PRODUCTS` (line items) |
| `ORDERPROMOTION` | **User-named** | `order_promotion_id` | `order_id` → `ORDERS`, `promotion_id` → `PROMOTIONS` |
| `PAYMENTS` | **User-named** | `payment_id` | `order_id` → `ORDERS` (1 order can have multiple attempts!) |
| `SHIPPERS` | **User-named** | `shipper_id` | 3 carriers (`BlueDart Express`, `Delhivery Air`, `SwiftPost Cargo`) |
| `SHIPMENTS` | Companion | `shipment_id` | `order_id` → `ORDERS`, `shipper_id` → `SHIPPERS`, `warehouse_id` → `WAREHOUSES` |

### Group 4 — Pre-Purchase, Post-Purchase & Audit (7 tables)
| Table | Type | PK | Connects To |
|---|---|---|---|
| `CART` | **User-named** | `cart_id` | `customer_id` → `CUSTOMERS` (`Active`, `Abandoned`, `Converted`) |
| `CARTITEMS` | **User-named** | `cart_item_id` | `cart_id` → `CART`, `product_id` → `PRODUCTS` |
| `WISHLIST` | **User-named** | `wishlist_id` | `customer_id` → `CUSTOMERS`, `product_id` → `PRODUCTS` |
| `REVIEW` | **User-named** | `review_id` | `product_id` → `PRODUCTS`, `customer_id` → `CUSTOMERS` (`rating` 1–5) |
| `RETURNS` | Companion | `return_id` | `order_id` → `ORDERS`, `product_id` → `PRODUCTS` |
| `REFUNDS` | Companion | `refund_id` | `return_id` → `RETURNS`, `payment_id` → `PAYMENTS` |
| `AUDITLOGS` | Companion | `log_id` | Standalone JSON audit history (`table_name`, `old_value`, `new_value`) |

---

## 2. Mermaid ER Diagram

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
```

---

## 3. Quick FK Join Cheat Sheet (Memorize These 6 Paths)

| Question Type | Shortest Join Path |
|---|---|
| Customer order history | `CUSTOMERS c` → `ORDERS o` ON `o.customer_id = c.customer_id` |
| Revenue by category | `CATEGORIES cat` → `PRODUCTS p` → `ORDERDETAILS od` → `ORDERS o` |
| City AOV (no duplicates!) | `ORDERS o` → `ADDRESSES a` ON **`o.shipping_address_id = a.address_id`** |
| Employee vs manager | `EMPLOYEES e` → `EMPLOYEES m` ON `e.manager_id = m.employee_id` |
| Full invoice | `ORDERS` + `CUSTOMERS` + `ORDERDETAILS` + `PRODUCTS` + `PAYMENTS` (aggregate payments first!) |
| Returns & refunds | `RETURNS r` → `PRODUCTS p` + `LEFT JOIN REFUNDS rf` ON `rf.return_id = r.return_id` |

---

## 4. Seed Data Edge Cases Built In (Why Queries Feel Realistic)

- **`EMPLOYEES` (13 rows):** CEO `Aarav` has `manager_id = NULL`; **3-way tie for 2nd highest salary (`140000`)**; **Sales tie for highest (`140000`)**; **2 employees earn > their manager** (`Rohan > Priya`, `Meera > Dev`).
- **`CUSTOMERS` (12 rows):** 2 duplicate emails (`rahul.verma@example.com`, `neha.kapoor@example.com`), **3 never ordered** (`ids 6, 10, 11`), **2 tied max orders** (`Ankit`, `Priya` = 4 each), **3 bought 2025 only** (`ids 4, 5, 7`), **2 bought all 5 categories** (`Ankit`, `Priya`).
- **`ORDERS` (20 rows):** Aug 2025–Jun 2026. **`order_id = 20` has `customer_id = NULL`** (guest checkout — demonstrates the `NOT IN` NULL trap!). Valid net total = `166,470.00`, valid AOV = `8,761.58`.
- **`PRODUCTS` (16 rows):** **2 unordered** (`Winter Trench Coat`, `Smart Rowing Machine`).
- **`PAYMENTS` (21 rows):** `Completed` / `Failed` / `Pending` / `Refunded`; **2 underpaid orders** (`18` partial, `19` failed + pending).
- **Other highlights:** 1 unused promo (`MONSOON20`), 3 abandoned carts, 5 wishlisted-not-bought items, 3 products with ≥ 3 reviews, 6 late + 1 delayed shipments, 8 low/zero-stock inventory rows, 1 supplier > 50k (`TechNova Distributors` = `107,200.00`).
