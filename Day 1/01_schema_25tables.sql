-- ============================================================================
-- E-Commerce Interview Prep Schema — 25 Tables (MySQL 8.0+)
-- ============================================================================
-- 14 User-Named Tables:
--   CUSTOMERS, ORDERS, ORDERPROMOTION, ORDERDETAILS, PROMOTIONS, PRODUCTS,
--   PAYMENTS, CART, CARTITEMS, REVIEW, WISHLIST, SHIPPERS, EMPLOYEES,
--   CATEGORIES
-- 11 Companion Tables:
--   DEPARTMENTS, ADDRESSES, SUPPLIERS, WAREHOUSES, INVENTORY, SHIPMENTS,
--   RETURNS, REFUNDS, COUPONS, CUSTOMERCOUPONS, AUDITLOGS
--
-- Seed data intentionally exercises ALL interview edge cases:
--   - EMPLOYEES: CEO with NULL manager_id, salary ties, dept highest tie,
--     employees earning MORE than their manager
--   - CUSTOMERS: duplicate emails, never ordered, total spend > 5000 from
--     small orders vs single order > 5000, tied max order count, 2025-only
--     buyers, customers who bought from EVERY category (relational division)
--   - ORDERS: spans 2025 & 2026 across 10+ months, includes 1 NULL
--     customer_id guest order to demonstrate the NOT IN NULL trap
--   - PAYMENTS: Completed/Pending/Failed/Refunded + underpaid orders
--   - PRODUCTS: 2 unordered products, high-revenue supplier > 50,000
--   - PROMOTIONS/ORDERPROMOTION: active used promos + 1 unused promo
--   - CART/CARTITEMS: abandoned & active carts
--   - WISHLIST: items wishlisted but never purchased
--   - REVIEW: >= 3 reviews on top-rated products
--   - SHIPPERS/SHIPMENTS: on-time, late delivered, and overdue in-transit
--   - WAREHOUSES/INVENTORY: low-stock & out-of-stock SKUs across warehouses
--   - RETURNS/REFUNDS: returned products with linked refunds
--   - COUPONS/CUSTOMERCOUPONS: redeemed & unredeemed coupons
--   - AUDITLOGS: realistic JSON audit trail samples
-- ============================================================================

CREATE DATABASE IF NOT EXISTS ecommerce_interview
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_0900_ai_ci;

USE ecommerce_interview;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS AUDITLOGS;
DROP TABLE IF EXISTS REFUNDS;
DROP TABLE IF EXISTS RETURNS;
DROP TABLE IF EXISTS REVIEW;
DROP TABLE IF EXISTS WISHLIST;
DROP TABLE IF EXISTS CARTITEMS;
DROP TABLE IF EXISTS CART;
DROP TABLE IF EXISTS SHIPMENTS;
DROP TABLE IF EXISTS SHIPPERS;
DROP TABLE IF EXISTS PAYMENTS;
DROP TABLE IF EXISTS ORDERPROMOTION;
DROP TABLE IF EXISTS ORDERDETAILS;
DROP TABLE IF EXISTS ORDERS;
DROP TABLE IF EXISTS CUSTOMERCOUPONS;
DROP TABLE IF EXISTS COUPONS;
DROP TABLE IF EXISTS PROMOTIONS;
DROP TABLE IF EXISTS INVENTORY;
DROP TABLE IF EXISTS WAREHOUSES;
DROP TABLE IF EXISTS PRODUCTS;
DROP TABLE IF EXISTS SUPPLIERS;
DROP TABLE IF EXISTS CATEGORIES;
DROP TABLE IF EXISTS ADDRESSES;
DROP TABLE IF EXISTS CUSTOMERS;
DROP TABLE IF EXISTS EMPLOYEES;
DROP TABLE IF EXISTS DEPARTMENTS;

SET FOREIGN_KEY_CHECKS = 1;

-- ============================================================================
-- GROUP 1: ORGANIZATION & PEOPLE
-- ============================================================================

CREATE TABLE DEPARTMENTS (
    department_id   INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    location        VARCHAR(100) NOT NULL,
    budget          DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    created_at      DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE EMPLOYEES (
    employee_id   INT AUTO_INCREMENT PRIMARY KEY,
    first_name    VARCHAR(60) NOT NULL,
    last_name     VARCHAR(60) NOT NULL,
    email         VARCHAR(150) NOT NULL UNIQUE,
    job_title     VARCHAR(100) NOT NULL,
    department_id INT NOT NULL,
    manager_id    INT NULL,
    salary        DECIMAL(10,2) NOT NULL,
    hire_date     DATE NOT NULL,
    is_active     TINYINT(1) NOT NULL DEFAULT 1,
    CONSTRAINT chk_employees_salary CHECK (salary > 0),
    CONSTRAINT fk_employees_department
        FOREIGN KEY (department_id) REFERENCES DEPARTMENTS(department_id),
    CONSTRAINT fk_employees_manager
        FOREIGN KEY (manager_id) REFERENCES EMPLOYEES(employee_id),
    INDEX idx_employees_dept_salary (department_id, salary)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE CUSTOMERS (
    customer_id  INT AUTO_INCREMENT PRIMARY KEY,
    first_name   VARCHAR(60) NOT NULL,
    last_name    VARCHAR(60) NOT NULL,
    email        VARCHAR(150) NOT NULL, -- intentionally NOT UNIQUE for Q02
    phone        VARCHAR(30) NULL,
    signup_date  DATE NOT NULL,
    loyalty_tier ENUM('Bronze','Silver','Gold','Platinum') NOT NULL DEFAULT 'Bronze',
    is_active    TINYINT(1) NOT NULL DEFAULT 1,
    INDEX idx_customers_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE ADDRESSES (
    address_id    INT AUTO_INCREMENT PRIMARY KEY,
    customer_id   INT NOT NULL,
    address_label ENUM('Home','Work','Billing','Other') NOT NULL DEFAULT 'Home',
    street_line1  VARCHAR(150) NOT NULL,
    city          VARCHAR(80) NOT NULL,
    state         VARCHAR(80) NOT NULL,
    postal_code   VARCHAR(20) NOT NULL,
    country       VARCHAR(60) NOT NULL DEFAULT 'India',
    is_default    TINYINT(1) NOT NULL DEFAULT 0,
    CONSTRAINT fk_addresses_customer
        FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id),
    INDEX idx_addresses_city (city)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ============================================================================
-- GROUP 2: CATALOG & SUPPLY CHAIN
-- ============================================================================

CREATE TABLE CATEGORIES (
    category_id        INT AUTO_INCREMENT PRIMARY KEY,
    category_name      VARCHAR(100) NOT NULL UNIQUE,
    description        VARCHAR(255) NULL,
    parent_category_id INT NULL,
    CONSTRAINT fk_categories_parent
        FOREIGN KEY (parent_category_id) REFERENCES CATEGORIES(category_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE SUPPLIERS (
    supplier_id   INT AUTO_INCREMENT PRIMARY KEY,
    supplier_name VARCHAR(120) NOT NULL UNIQUE,
    contact_name  VARCHAR(100) NOT NULL,
    contact_email VARCHAR(150) NOT NULL,
    phone         VARCHAR(30) NULL,
    city          VARCHAR(80) NOT NULL,
    country       VARCHAR(60) NOT NULL DEFAULT 'India'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE PRODUCTS (
    product_id   INT AUTO_INCREMENT PRIMARY KEY,
    sku          VARCHAR(40) NOT NULL UNIQUE,
    product_name VARCHAR(150) NOT NULL,
    category_id  INT NOT NULL,
    supplier_id  INT NOT NULL,
    unit_price   DECIMAL(10,2) NOT NULL,
    cost_price   DECIMAL(10,2) NOT NULL,
    is_active    TINYINT(1) NOT NULL DEFAULT 1,
    created_at   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_products_unit_price CHECK (unit_price >= 0),
    CONSTRAINT chk_products_cost_price CHECK (cost_price >= 0),
    CONSTRAINT fk_products_category
        FOREIGN KEY (category_id) REFERENCES CATEGORIES(category_id),
    CONSTRAINT fk_products_supplier
        FOREIGN KEY (supplier_id) REFERENCES SUPPLIERS(supplier_id),
    INDEX idx_products_cat_price (category_id, unit_price)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE WAREHOUSES (
    warehouse_id   INT AUTO_INCREMENT PRIMARY KEY,
    warehouse_name VARCHAR(100) NOT NULL UNIQUE,
    city           VARCHAR(80) NOT NULL,
    state          VARCHAR(80) NOT NULL,
    capacity_units INT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE INVENTORY (
    inventory_id      INT AUTO_INCREMENT PRIMARY KEY,
    warehouse_id      INT NOT NULL,
    product_id        INT NOT NULL,
    quantity_on_hand  INT NOT NULL DEFAULT 0,
    reorder_level     INT NOT NULL DEFAULT 15,
    last_restocked_at DATETIME NULL,
    CONSTRAINT chk_inventory_qty CHECK (quantity_on_hand >= 0),
    CONSTRAINT uq_wh_product UNIQUE (warehouse_id, product_id),
    CONSTRAINT fk_inventory_warehouse
        FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSES(warehouse_id),
    CONSTRAINT fk_inventory_product
        FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ============================================================================
-- GROUP 3: ORDERS, DISCOUNTS, PAYMENTS & FULFILLMENT
-- ============================================================================

CREATE TABLE PROMOTIONS (
    promotion_id   INT AUTO_INCREMENT PRIMARY KEY,
    promo_code     VARCHAR(40) NOT NULL UNIQUE,
    promo_name     VARCHAR(120) NOT NULL,
    discount_type  ENUM('PERCENT','FIXED') NOT NULL,
    discount_value DECIMAL(10,2) NOT NULL,
    start_date     DATE NOT NULL,
    end_date       DATE NOT NULL,
    is_active      TINYINT(1) NOT NULL DEFAULT 1,
    CONSTRAINT chk_promotions_value CHECK (discount_value > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE COUPONS (
    coupon_id        INT AUTO_INCREMENT PRIMARY KEY,
    coupon_code      VARCHAR(40) NOT NULL UNIQUE,
    description      VARCHAR(150) NOT NULL,
    discount_amount  DECIMAL(10,2) NOT NULL,
    min_order_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    expiry_date      DATE NOT NULL,
    CONSTRAINT chk_coupons_discount CHECK (discount_amount > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE CUSTOMERCOUPONS (
    customer_coupon_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id        INT NOT NULL,
    coupon_id          INT NOT NULL,
    assigned_date      DATE NOT NULL,
    redeemed_date      DATE NULL,
    is_redeemed        TINYINT(1) NOT NULL DEFAULT 0,
    CONSTRAINT uq_cust_coupon UNIQUE (customer_id, coupon_id),
    CONSTRAINT fk_custcoupons_customer
        FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id),
    CONSTRAINT fk_custcoupons_coupon
        FOREIGN KEY (coupon_id) REFERENCES COUPONS(coupon_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE ORDERS (
    order_id               INT AUTO_INCREMENT PRIMARY KEY,
    customer_id            INT NULL, -- NULL allowed for guest/legacy order (Q05 NOT IN trap)
    shipping_address_id    INT NULL,
    handled_by_employee_id INT NULL,
    order_date             DATETIME NOT NULL,
    order_status           ENUM('Pending','Confirmed','Shipped','Delivered','Cancelled','Returned') NOT NULL DEFAULT 'Pending',
    subtotal_amount        DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    discount_amount        DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    tax_amount             DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    total_amount           DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    CONSTRAINT fk_orders_customer
        FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id),
    CONSTRAINT fk_orders_address
        FOREIGN KEY (shipping_address_id) REFERENCES ADDRESSES(address_id),
    CONSTRAINT fk_orders_employee
        FOREIGN KEY (handled_by_employee_id) REFERENCES EMPLOYEES(employee_id),
    INDEX idx_orders_cust_date (customer_id, order_date),
    INDEX idx_orders_status_date (order_status, order_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE ORDERDETAILS (
    order_detail_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id        INT NOT NULL,
    product_id      INT NOT NULL,
    quantity        INT NOT NULL,
    unit_price      DECIMAL(10,2) NOT NULL,
    line_discount   DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    line_total      DECIMAL(12,2) NOT NULL,
    CONSTRAINT chk_orderdetails_qty CHECK (quantity > 0),
    CONSTRAINT chk_orderdetails_price CHECK (unit_price >= 0),
    CONSTRAINT uq_order_product UNIQUE (order_id, product_id),
    CONSTRAINT fk_orderdetails_order
        FOREIGN KEY (order_id) REFERENCES ORDERS(order_id),
    CONSTRAINT fk_orderdetails_product
        FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE ORDERPROMOTION (
    order_promotion_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id           INT NOT NULL,
    promotion_id       INT NOT NULL,
    discount_applied   DECIMAL(10,2) NOT NULL,
    applied_at         DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_orderpromo_discount CHECK (discount_applied >= 0),
    CONSTRAINT uq_order_promo UNIQUE (order_id, promotion_id),
    CONSTRAINT fk_orderpromo_order
        FOREIGN KEY (order_id) REFERENCES ORDERS(order_id),
    CONSTRAINT fk_orderpromo_promotion
        FOREIGN KEY (promotion_id) REFERENCES PROMOTIONS(promotion_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE PAYMENTS (
    payment_id      INT AUTO_INCREMENT PRIMARY KEY,
    order_id        INT NOT NULL,
    payment_date    DATETIME NOT NULL,
    payment_method  ENUM('Card','UPI','NetBanking','Wallet','COD') NOT NULL,
    payment_status  ENUM('Completed','Pending','Failed','Refunded') NOT NULL,
    amount          DECIMAL(12,2) NOT NULL,
    transaction_ref VARCHAR(80) NULL UNIQUE,
    CONSTRAINT chk_payments_amount CHECK (amount >= 0),
    CONSTRAINT fk_payments_order
        FOREIGN KEY (order_id) REFERENCES ORDERS(order_id),
    INDEX idx_payments_status (payment_status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE SHIPPERS (
    shipper_id    INT AUTO_INCREMENT PRIMARY KEY,
    shipper_name  VARCHAR(100) NOT NULL UNIQUE,
    phone         VARCHAR(30) NULL,
    support_email VARCHAR(150) NULL,
    avg_sla_days  INT NOT NULL DEFAULT 4
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE SHIPMENTS (
    shipment_id     INT AUTO_INCREMENT PRIMARY KEY,
    order_id        INT NOT NULL,
    shipper_id      INT NOT NULL,
    warehouse_id    INT NOT NULL,
    tracking_number VARCHAR(60) NOT NULL UNIQUE,
    shipped_date    DATE NOT NULL,
    promised_date   DATE NOT NULL,
    delivered_date  DATE NULL,
    shipment_status ENUM('In Transit','Delivered','Delayed','Returned') NOT NULL DEFAULT 'In Transit',
    CONSTRAINT fk_shipments_order
        FOREIGN KEY (order_id) REFERENCES ORDERS(order_id),
    CONSTRAINT fk_shipments_shipper
        FOREIGN KEY (shipper_id) REFERENCES SHIPPERS(shipper_id),
    CONSTRAINT fk_shipments_warehouse
        FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSES(warehouse_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ============================================================================
-- GROUP 4: PRE-PURCHASE, POST-PURCHASE & AUDIT
-- ============================================================================

CREATE TABLE CART (
    cart_id     INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    cart_status ENUM('Active','Abandoned','Converted') NOT NULL DEFAULT 'Active',
    created_at  DATETIME NOT NULL,
    updated_at  DATETIME NOT NULL,
    CONSTRAINT fk_cart_customer
        FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE CARTITEMS (
    cart_item_id INT AUTO_INCREMENT PRIMARY KEY,
    cart_id      INT NOT NULL,
    product_id   INT NOT NULL,
    quantity     INT NOT NULL,
    added_at     DATETIME NOT NULL,
    CONSTRAINT chk_cartitems_qty CHECK (quantity > 0),
    CONSTRAINT uq_cart_product UNIQUE (cart_id, product_id),
    CONSTRAINT fk_cartitems_cart
        FOREIGN KEY (cart_id) REFERENCES CART(cart_id),
    CONSTRAINT fk_cartitems_product
        FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE WISHLIST (
    wishlist_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    product_id  INT NOT NULL,
    added_at    DATETIME NOT NULL,
    CONSTRAINT uq_wish_cust_prod UNIQUE (customer_id, product_id),
    CONSTRAINT fk_wishlist_customer
        FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id),
    CONSTRAINT fk_wishlist_product
        FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE REVIEW (
    review_id            INT AUTO_INCREMENT PRIMARY KEY,
    product_id           INT NOT NULL,
    customer_id          INT NOT NULL,
    rating               TINYINT NOT NULL,
    review_title         VARCHAR(120) NULL,
    review_text          TEXT NULL,
    review_date          DATE NOT NULL,
    is_verified_purchase TINYINT(1) NOT NULL DEFAULT 1,
    CONSTRAINT chk_review_rating CHECK (rating BETWEEN 1 AND 5),
    CONSTRAINT fk_review_product
        FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id),
    CONSTRAINT fk_review_customer
        FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE RETURNS (
    return_id     INT AUTO_INCREMENT PRIMARY KEY,
    order_id      INT NOT NULL,
    product_id    INT NOT NULL,
    quantity      INT NOT NULL,
    return_reason VARCHAR(150) NOT NULL,
    return_date   DATE NOT NULL,
    return_status ENUM('Requested','Approved','Received','Rejected') NOT NULL DEFAULT 'Requested',
    CONSTRAINT chk_returns_qty CHECK (quantity > 0),
    CONSTRAINT fk_returns_order
        FOREIGN KEY (order_id) REFERENCES ORDERS(order_id),
    CONSTRAINT fk_returns_product
        FOREIGN KEY (product_id) REFERENCES PRODUCTS(product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE REFUNDS (
    refund_id     INT AUTO_INCREMENT PRIMARY KEY,
    return_id     INT NOT NULL,
    payment_id    INT NOT NULL,
    refund_amount DECIMAL(12,2) NOT NULL,
    refund_date   DATE NOT NULL,
    refund_method ENUM('Original','StoreCredit','BankTransfer') NOT NULL DEFAULT 'Original',
    refund_status ENUM('Processed','Pending','Failed') NOT NULL DEFAULT 'Processed',
    CONSTRAINT chk_refunds_amount CHECK (refund_amount > 0),
    CONSTRAINT fk_refunds_return
        FOREIGN KEY (return_id) REFERENCES RETURNS(return_id),
    CONSTRAINT fk_refunds_payment
        FOREIGN KEY (payment_id) REFERENCES PAYMENTS(payment_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE AUDITLOGS (
    log_id      BIGINT AUTO_INCREMENT PRIMARY KEY,
    table_name  VARCHAR(60) NOT NULL,
    record_id   VARCHAR(40) NOT NULL,
    action_type ENUM('INSERT','UPDATE','DELETE') NOT NULL,
    changed_by  VARCHAR(80) NOT NULL,
    old_value   JSON NULL,
    new_value   JSON NULL,
    changed_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_audit_table_time (table_name, changed_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ============================================================================
-- SEED DATA
-- ============================================================================

INSERT INTO DEPARTMENTS (department_id, department_name, location, budget, created_at) VALUES
(1, 'Engineering', 'Bengaluru', 1500000.00, '2023-01-10 09:00:00'),
(2, 'Sales',       'Mumbai',    1100000.00, '2023-01-10 09:00:00'),
(3, 'Operations',  'Delhi',      850000.00, '2023-02-01 09:00:00'),
(4, 'Finance',     'Hyderabad',  600000.00, '2023-02-15 09:00:00'),
(5, 'Support',     'Pune',       450000.00, '2023-03-01 09:00:00');

-- Edge cases:
--   * Aarav (1) is CEO with manager_id = NULL, salary = 180000 (1st highest)
--   * 2nd highest salary is 140000 (3-way tie: Rohan, Neha, Karan)
--   * Dept 2 (Sales) highest salary ties Neha & Karan at 140000
--   * Employees earning > manager: Rohan (140k > Priya 130k), Meera (118k > Dev 110k)
INSERT INTO EMPLOYEES (employee_id, first_name, last_name, email, job_title, department_id, manager_id, salary, hire_date, is_active) VALUES
(1,  'Aarav',     'Mehta',    'aarav.mehta@company.com',    'CEO',                  1, NULL, 180000.00, '2021-01-15', 1),
(2,  'Priya',     'Nair',     'priya.nair@company.com',     'VP Engineering',       1, 1,    130000.00, '2021-06-01', 1),
(3,  'Rohan',     'Kapoor',   'rohan.kapoor@company.com',   'Staff Engineer',       1, 2,    140000.00, '2022-03-10', 1),
(4,  'Sneha',     'Iyer',     'sneha.iyer@company.com',     'Senior Engineer',      1, 2,    115000.00, '2022-09-05', 1),
(5,  'Vikram',    'Rao',      'vikram.rao@company.com',     'Junior Engineer',      1, 4,     80000.00, '2024-02-12', 1),
(6,  'Neha',      'Sharma',   'neha.sharma@company.com',    'VP Sales',             2, 1,    140000.00, '2021-08-20', 1),
(7,  'Karan',     'Verma',    'karan.verma@company.com',    'Enterprise AE',        2, 6,    140000.00, '2022-05-14', 1),
(8,  'Ananya',    'Das',      'ananya.das@company.com',     'Account Executive',    2, 6,     95000.00, '2023-11-01', 1),
(9,  'Dev',       'Patel',    'dev.patel@company.com',      'Operations Manager',   3, 1,    110000.00, '2022-01-18', 1),
(10, 'Meera',     'Joshi',    'meera.joshi@company.com',    'Supply Chain Analyst', 3, 9,    118000.00, '2023-04-22', 1),
(11, 'Siddharth', 'Roy',      'siddharth.roy@company.com',  'Finance Lead',         4, 1,    125000.00, '2022-07-11', 1),
(12, 'Pooja',     'Kulkarni', 'pooja.kulkarni@company.com', 'Support Lead',         5, 1,     90000.00, '2023-01-30', 1),
(13, 'Amit',      'Gupta',    'amit.gupta@company.com',     'Support Agent',        5, 12,    65000.00, '2024-06-03', 1);

-- Edge cases:
--   * Duplicate emails: rahul.verma@example.com (ids 3,4), neha.kapoor@example.com (ids 5,6)
--   * Never ordered: ids 6, 10, 11
--   * Bought in ALL 5 categories: ids 1 (Ankit), 2 (Priya)
--   * Tied max order count (4 non-cancelled orders): ids 1 (Ankit), 2 (Priya)
--   * Bought in 2025 but NOT 2026: ids 4 (Rahul dup), 5 (Neha), 7 (Arjun)
--   * Total spend > 5000 from multiple small orders (< 5000 each): id 3 (Rahul)
INSERT INTO CUSTOMERS (customer_id, first_name, last_name, email, phone, signup_date, loyalty_tier, is_active) VALUES
(1,  'Ankit',  'Sharma', 'ankit.sharma@example.com', '9810010001', '2024-11-12', 'Platinum', 1),
(2,  'Priya',  'Menon',  'priya.menon@example.com',  '9810010002', '2024-12-03', 'Platinum', 1),
(3,  'Rahul',  'Verma',  'rahul.verma@example.com',  '9810010003', '2025-01-19', 'Gold',     1),
(4,  'Rahul',  'Verma',  'rahul.verma@example.com',  '9810010004', '2025-03-08', 'Bronze',   0),
(5,  'Neha',   'Kapoor', 'neha.kapoor@example.com',  '9810010005', '2025-02-14', 'Silver',   1),
(6,  'Neha',   'Kapoor', 'neha.kapoor@example.com',  '9810010006', '2025-04-21', 'Bronze',   0),
(7,  'Arjun',  'Nair',   'arjun.nair@example.com',   '9810010007', '2025-05-10', 'Silver',   1),
(8,  'Divya',  'Reddy',  'divya.reddy@example.com',  '9810010008', '2025-07-22', 'Gold',     1),
(9,  'Kabir',  'Joshi',  'kabir.joshi@example.com',  '9810010009', '2025-08-30', 'Bronze',   1),
(10, 'Meera',  'Pillai', 'meera.pillai@example.com', '9810010010', '2025-11-05', 'Bronze',   1),
(11, 'Vikram', 'Singh',  'vikram.singh@example.com', '9810010011', '2026-01-12', 'Bronze',   1),
(12, 'Sana',   'Khan',   'sana.khan@example.com',    '9810010012', '2026-02-04', 'Silver',   1);

INSERT INTO ADDRESSES (address_id, customer_id, address_label, street_line1, city, state, postal_code, country, is_default) VALUES
(1,  1,  'Home', '14 Marine Drive',          'Mumbai',    'Maharashtra', '400001', 'India', 1),
(2,  1,  'Work', '88 BKC Tower',             'Mumbai',    'Maharashtra', '400051', 'India', 0),
(3,  2,  'Home', '22 Indiranagar 100ft Rd',  'Bengaluru', 'Karnataka',   '560038', 'India', 1),
(4,  2,  'Work', '7 Outer Ring Tech Park',   'Bengaluru', 'Karnataka',   '560103', 'India', 0),
(5,  3,  'Home', '5 Connaught Place',        'Delhi',     'Delhi',       '110001', 'India', 1),
(6,  4,  'Home', '19 Karol Bagh Main Rd',    'Delhi',     'Delhi',       '110005', 'India', 1),
(7,  5,  'Home', '31 Banjara Hills Rd 12',   'Hyderabad', 'Telangana',   '500034', 'India', 1),
(8,  6,  'Home', '9 Jubilee Hills Rd 36',    'Hyderabad', 'Telangana',   '500033', 'India', 1),
(9,  7,  'Home', '44 Adyar Main Rd',         'Chennai',   'Tamil Nadu',  '600020', 'India', 1),
(10, 8,  'Home', '12 Koregaon Park Lane 5',  'Pune',      'Maharashtra', '411001', 'India', 1),
(11, 9,  'Home', '76 Bandra West Hill Rd',   'Mumbai',    'Maharashtra', '400050', 'India', 1),
(12, 10, 'Home', '18 Koramangala 4th Block', 'Bengaluru', 'Karnataka',   '560034', 'India', 1),
(13, 11, 'Home', '27 Hauz Khas Village',     'Delhi',     'Delhi',       '110016', 'India', 1),
(14, 12, 'Home', '63 Park Street',           'Kolkata',   'West Bengal', '700016', 'India', 1);

INSERT INTO CATEGORIES (category_id, category_name, description, parent_category_id) VALUES
(1, 'Electronics',    'Laptops, audio, peripherals, and cameras',   NULL),
(2, 'Home & Kitchen', 'Appliances and cookware for modern homes',   NULL),
(3, 'Apparel',        'Seasonal clothing and travel essentials',    NULL),
(4, 'Books',          'Technical, career, and interview prep books',NULL),
(5, 'Fitness',        'Strength, yoga, and cardio equipment',       NULL);

INSERT INTO SUPPLIERS (supplier_id, supplier_name, contact_name, contact_email, phone, city, country) VALUES
(1, 'TechNova Distributors', 'Rajesh Khanna',  'rajesh@technova.in',    '9900110001', 'Bengaluru', 'India'),
(2, 'HomeCraft Wholesale',   'Sunita Rao',     'sunita@homecraft.in',   '9900110002', 'Mumbai',    'India'),
(3, 'UrbanThread Mills',     'Manish Malhotra','manish@urbanthread.in', '9900110003', 'Delhi',     'India'),
(4, 'PageTurner Press',      'Kavita Desai',   'kavita@pageturner.in',  '9900110004', 'Chennai',   'India'),
(5, 'FitGear Imports',       'Deepak Joshi',   'deepak@fitgear.in',     '9900110005', 'Pune',      'India');

-- Unordered products for Q08: product_id 10 (Winter Trench Coat), 16 (Smart Rowing Machine)
INSERT INTO PRODUCTS (product_id, sku, product_name, category_id, supplier_id, unit_price, cost_price, is_active, created_at) VALUES
(1,  'SKU-EL-001', 'UltraBook Pro 14',        1, 1, 42000.00, 34000.00, 1, '2025-01-05 10:00:00'),
(2,  'SKU-EL-002', 'Noise-Cancel Headphones', 1, 1,  4500.00,  2800.00, 1, '2025-01-06 10:00:00'),
(3,  'SKU-EL-003', 'Mechanical Keyboard',     1, 1,  3200.00,  1900.00, 1, '2025-01-07 10:00:00'),
(4,  'SKU-EL-004', '4K Webcam',               1, 1,  5500.00,  3600.00, 1, '2025-01-08 10:00:00'),
(5,  'SKU-HK-001', 'Espresso Maker',          2, 2,  8500.00,  5500.00, 1, '2025-01-10 10:00:00'),
(6,  'SKU-HK-002', 'Air Fryer XL',            2, 2,  4200.00,  2600.00, 1, '2025-01-11 10:00:00'),
(7,  'SKU-HK-003', 'Cast Iron Skillet',       2, 2,  1800.00,  1000.00, 1, '2025-01-12 10:00:00'),
(8,  'SKU-AP-001', 'Merino Wool Sweater',     3, 3,  2800.00,  1500.00, 1, '2025-01-14 10:00:00'),
(9,  'SKU-AP-002', 'Linen Travel Shirt',      3, 3,  1500.00,   800.00, 1, '2025-01-15 10:00:00'),
(10, 'SKU-AP-003', 'Winter Trench Coat',      3, 3,  6200.00,  3800.00, 1, '2025-01-16 10:00:00'),
(11, 'SKU-BK-001', 'SQL Mastery Guide',       4, 4,   750.00,   350.00, 1, '2025-01-18 10:00:00'),
(12, 'SKU-BK-002', 'Python Interview Prep',   4, 4,   650.00,   300.00, 1, '2025-01-19 10:00:00'),
(13, 'SKU-BK-003', 'System Design Handbook',  4, 4,   900.00,   420.00, 1, '2025-01-20 10:00:00'),
(14, 'SKU-FT-001', 'Adjustable Dumbbells',    5, 5,  5200.00,  3200.00, 1, '2025-01-22 10:00:00'),
(15, 'SKU-FT-002', 'Cork Yoga Mat',           5, 5,  1200.00,   600.00, 1, '2025-01-23 10:00:00'),
(16, 'SKU-FT-003', 'Smart Rowing Machine',    5, 5, 28000.00, 19000.00, 1, '2025-01-24 10:00:00');

INSERT INTO WAREHOUSES (warehouse_id, warehouse_name, city, state, capacity_units) VALUES
(1, 'West Hub',  'Mumbai',    'Maharashtra', 5000),
(2, 'South Hub', 'Bengaluru', 'Karnataka',   6000),
(3, 'North Hub', 'Delhi',     'Delhi',       4500);

-- Edge case: low-stock (<= reorder_level) & zero-stock items for Q19
INSERT INTO INVENTORY (inventory_id, warehouse_id, product_id, quantity_on_hand, reorder_level, last_restocked_at) VALUES
(1,  1, 1,  4,  10, '2026-05-01 08:00:00'), -- LOW
(2,  2, 1, 18,  10, '2026-05-20 08:00:00'),
(3,  1, 2, 35,  15, '2026-05-10 08:00:00'),
(4,  2, 2,  6,  15, '2026-04-28 08:00:00'), -- LOW
(5,  3, 3,  0,  12, '2026-03-15 08:00:00'), -- OUT OF STOCK
(6,  2, 4, 22,  10, '2026-05-12 08:00:00'),
(7,  1, 5,  5,  10, '2026-04-20 08:00:00'), -- LOW
(8,  3, 6, 28,  15, '2026-05-18 08:00:00'),
(9,  1, 7, 40,  15, '2026-05-05 08:00:00'),
(10, 3, 8,  8,  15, '2026-04-12 08:00:00'), -- LOW
(11, 1, 9, 50,  20, '2026-05-22 08:00:00'),
(12, 3, 10, 14, 10, '2026-02-01 08:00:00'),
(13, 2, 11, 80, 25, '2026-05-25 08:00:00'),
(14, 2, 12, 10, 25, '2026-04-10 08:00:00'), -- LOW
(15, 1, 13, 45, 20, '2026-05-14 08:00:00'),
(16, 1, 14,  3,  8, '2026-04-22 08:00:00'), -- LOW
(17, 2, 15, 60, 20, '2026-05-19 08:00:00'),
(18, 3, 16,  5,  5, '2026-02-14 08:00:00'); -- AT REORDER LEVEL

INSERT INTO PROMOTIONS (promotion_id, promo_code, promo_name, discount_type, discount_value, start_date, end_date, is_active) VALUES
(1, 'NEWYEAR26', 'New Year 10% Off',      'PERCENT', 10.00, '2026-01-01', '2026-01-31', 1),
(2, 'FLAT500',   'Flat 500 Fest Offer',   'FIXED',  500.00, '2025-10-01', '2026-12-31', 1),
(3, 'TECH15',    'Tech Days 15% Off',     'PERCENT', 15.00, '2025-08-01', '2026-06-30', 1),
(4, 'MONSOON20', 'Monsoon Preview (Off)', 'PERCENT', 20.00, '2026-07-01', '2026-08-31', 0);

INSERT INTO COUPONS (coupon_id, coupon_code, description, discount_amount, min_order_amount, expiry_date) VALUES
(1, 'SAVE300',    'Rs 300 off orders above 1500',  300.00, 1500.00, '2026-12-31'),
(2, 'VIP1000',    'Rs 1000 off orders above 5000',1000.00, 5000.00, '2026-12-31'),
(3, 'WELCOME150', 'Rs 150 off first order',        150.00,  500.00, '2026-12-31'),
(4, 'FIT400',     'Rs 400 off fitness gear',       400.00, 2000.00, '2026-12-31');

INSERT INTO CUSTOMERCOUPONS (customer_coupon_id, customer_id, coupon_id, assigned_date, redeemed_date, is_redeemed) VALUES
(1, 1,  2, '2025-08-01', '2025-08-15', 1),
(2, 2,  2, '2025-09-01', '2025-11-18', 1),
(3, 3,  1, '2025-10-01', '2025-10-20', 1),
(4, 8,  2, '2026-02-01', '2026-02-14', 1),
(5, 9,  3, '2025-09-01', '2025-09-12', 1),
(6, 12, 1, '2026-03-01', '2026-03-18', 1),
(7, 11, 3, '2026-01-15', NULL,         0);

-- ORDERS (20 rows; order_id = 20 has NULL customer_id for NOT IN NULL trap!)
-- Exact reconciliation: total_amount = subtotal_amount - discount_amount + tax_amount
-- (tax_amount = 0.00 kept intentionally clean so mental math matches SQL checks)
INSERT INTO ORDERS (order_id, customer_id, shipping_address_id, handled_by_employee_id, order_date, order_status, subtotal_amount, discount_amount, tax_amount, total_amount) VALUES
-- 2025 Orders
(1,  1,    1,    7,  '2025-08-15 11:20:00', 'Delivered', 42750.00, 1000.00, 0.00, 41750.00), -- Ankit #1: Cat 1,4 (single > 5000)
(2,  5,    7,    8,  '2025-08-25 14:10:00', 'Delivered',  4200.00,    0.00, 0.00,  4200.00), -- Neha #1 (2025-only)
(3,  9,    11,   8,  '2025-09-12 09:45:00', 'Delivered',  1400.00,  150.00, 0.00,  1250.00), -- Kabir #1
(4,  2,    3,    7,  '2025-09-20 16:30:00', 'Delivered',  8500.00,    0.00, 0.00,  8500.00), -- Priya #1: Cat 2 (single > 5000)
(5,  3,    5,    8,  '2025-10-20 10:15:00', 'Delivered',  3200.00,  300.00, 0.00,  2900.00), -- Rahul #1 (< 5000 single)
(6,  4,    6,    8,  '2025-10-28 18:00:00', 'Delivered',  1500.00,    0.00, 0.00,  1500.00), -- Rahul dup #1 (2025-only)
(7,  7,    9,    7,  '2025-11-05 13:40:00', 'Delivered',  5200.00,  500.00, 0.00,  4700.00), -- Arjun #1 (2025-only)
(8,  2,    3,    7,  '2025-11-18 19:05:00', 'Delivered', 43200.00, 1000.00, 0.00, 42200.00), -- Priya #2: Cat 1,5 (single > 5000)
(9,  5,    7,    8,  '2025-12-08 12:15:00', 'Returned',   4500.00,    0.00, 0.00,  4500.00), -- Neha #2 (2025-only, returned)
(10, 1,    2,    7,  '2025-12-22 15:50:00', 'Delivered', 10300.00,  500.00, 0.00,  9800.00), -- Ankit #2: Cat 2 (single > 5000)
-- 2026 Orders
(11, 2,    4,    7,  '2026-01-12 10:30:00', 'Delivered',  4300.00,  430.00, 0.00,  3870.00), -- Priya #3: Cat 3
(12, 3,    5,    8,  '2026-01-25 17:20:00', 'Delivered',  2800.00,    0.00, 0.00,  2800.00), -- Rahul #2 (< 5000 single; total 5700 > 5000!)
(13, 8,    10,   7,  '2026-02-14 11:00:00', 'Delivered', 11000.00, 1000.00, 0.00, 10000.00), -- Divya #1 (single > 5000)
(14, 1,    1,    7,  '2026-02-28 20:10:00', 'Delivered',  4300.00,    0.00, 0.00,  4300.00), -- Ankit #3: Cat 3
(15, 12,   14,   8,  '2026-03-18 13:05:00', 'Delivered', 13000.00,  300.00, 0.00, 12700.00), -- Sana #1 (coupon + above AOV)
(16, 9,    11,   8,  '2026-04-04 15:40:00', 'Delivered',  2400.00,    0.00, 0.00,  2400.00), -- Kabir #2
(17, 2,    3,    7,  '2026-04-21 12:30:00', 'Delivered',  2300.00,    0.00, 0.00,  2300.00), -- Priya #4: Cat 4 (ALL 5 categories!)
(18, 1,    1,    7,  '2026-05-10 14:25:00', 'Shipped',    6400.00,    0.00, 0.00,  6400.00), -- Ankit #4: Cat 5 (ALL 5 categories!)
(19, 8,    10,   8,  '2026-06-02 09:50:00', 'Pending',    4500.00,  500.00, 0.00,  4000.00), -- Divya #2 (underpaid / pending)
(20, NULL, NULL, 8,  '2026-06-10 16:00:00', 'Confirmed',   900.00,    0.00, 0.00,   900.00); -- Guest order: NULL customer_id!

INSERT INTO ORDERDETAILS (order_detail_id, order_id, product_id, quantity, unit_price, line_discount, line_total) VALUES
-- Order 1 (Ankit): UltraBook Pro 14 + SQL Mastery Guide = 42750
(1,  1,  1,  1, 42000.00, 0.00, 42000.00),
(2,  1,  11, 1,   750.00, 0.00,   750.00),
-- Order 2 (Neha): Air Fryer XL = 4200
(3,  2,  6,  1,  4200.00, 0.00,  4200.00),
-- Order 3 (Kabir): SQL Mastery Guide + Python Interview Prep = 1400
(4,  3,  11, 1,   750.00, 0.00,   750.00),
(5,  3,  12, 1,   650.00, 0.00,   650.00),
-- Order 4 (Priya): Espresso Maker = 8500
(6,  4,  5,  1,  8500.00, 0.00,  8500.00),
-- Order 5 (Rahul): Mechanical Keyboard = 3200
(7,  5,  3,  1,  3200.00, 0.00,  3200.00),
-- Order 6 (Rahul dup): Linen Travel Shirt = 1500
(8,  6,  9,  1,  1500.00, 0.00,  1500.00),
-- Order 7 (Arjun): Adjustable Dumbbells = 5200
(9,  7,  14, 1,  5200.00, 0.00,  5200.00),
-- Order 8 (Priya): UltraBook Pro 14 + Cork Yoga Mat = 43200
(10, 8,  1,  1, 42000.00, 0.00, 42000.00),
(11, 8,  15, 1,  1200.00, 0.00,  1200.00),
-- Order 9 (Neha): Noise-Cancel Headphones = 4500 (later returned)
(12, 9,  2,  1,  4500.00, 0.00,  4500.00),
-- Order 10 (Ankit): Espresso Maker + Cast Iron Skillet = 10300
(13, 10, 5,  1,  8500.00, 0.00,  8500.00),
(14, 10, 7,  1,  1800.00, 0.00,  1800.00),
-- Order 11 (Priya): Merino Wool Sweater + Linen Travel Shirt = 4300
(15, 11, 8,  1,  2800.00, 0.00,  2800.00),
(16, 11, 9,  1,  1500.00, 0.00,  1500.00),
-- Order 12 (Rahul): Merino Wool Sweater = 2800
(17, 12, 8,  1,  2800.00, 0.00,  2800.00),
-- Order 13 (Divya): 4K Webcam x2 = 11000
(18, 13, 4,  2,  5500.00, 0.00, 11000.00),
-- Order 14 (Ankit): Merino Wool Sweater + Linen Travel Shirt = 4300
(19, 14, 8,  1,  2800.00, 0.00,  2800.00),
(20, 14, 9,  1,  1500.00, 0.00,  1500.00),
-- Order 15 (Sana): Espresso Maker + Noise-Cancel Headphones = 13000
(21, 15, 5,  1,  8500.00, 0.00,  8500.00),
(22, 15, 2,  1,  4500.00, 0.00,  4500.00),
-- Order 16 (Kabir): Cork Yoga Mat x2 = 2400
(23, 16, 15, 2,  1200.00, 0.00,  2400.00),
-- Order 17 (Priya): SQL Mastery Guide + Python Interview Prep + System Design Handbook = 2300
(24, 17, 11, 1,   750.00, 0.00,   750.00),
(25, 17, 12, 1,   650.00, 0.00,   650.00),
(26, 17, 13, 1,   900.00, 0.00,   900.00),
-- Order 18 (Ankit): Adjustable Dumbbells + Cork Yoga Mat = 6400
(27, 18, 14, 1,  5200.00, 0.00,  5200.00),
(28, 18, 15, 1,  1200.00, 0.00,  1200.00),
-- Order 19 (Divya): Noise-Cancel Headphones = 4500
(29, 19, 2,  1,  4500.00, 0.00,  4500.00),
-- Order 20 (Guest NULL): System Design Handbook = 900
(30, 20, 13, 1,   900.00, 0.00,   900.00);

INSERT INTO ORDERPROMOTION (order_promotion_id, order_id, promotion_id, discount_applied, applied_at) VALUES
(1, 7,  2, 500.00, '2025-11-05 13:40:00'), -- FLAT500
(2, 10, 2, 500.00, '2025-12-22 15:50:00'), -- FLAT500
(3, 11, 1, 430.00, '2026-01-12 10:30:00'), -- NEWYEAR26 (10% of 4300)
(4, 13, 3, 1000.00,'2026-02-14 11:00:00'), -- TECH15 capped/promo applied
(5, 19, 2, 500.00, '2026-06-02 09:50:00'); -- FLAT500

-- Edge cases: Completed, Pending, Failed, Refunded + underpaid orders (Order 18 & Order 19!)
INSERT INTO PAYMENTS (payment_id, order_id, payment_date, payment_method, payment_status, amount, transaction_ref) VALUES
(1,  1,  '2025-08-15 11:21:00', 'Card',       'Completed', 41750.00, 'TXN-2025-0001'),
(2,  2,  '2025-08-25 14:12:00', 'UPI',        'Completed',  4200.00, 'TXN-2025-0002'),
(3,  3,  '2025-09-12 09:46:00', 'Wallet',     'Completed',  1250.00, 'TXN-2025-0003'),
(4,  4,  '2025-09-20 16:31:00', 'NetBanking', 'Completed',  8500.00, 'TXN-2025-0004'),
(5,  5,  '2025-10-20 10:17:00', 'UPI',        'Completed',  2900.00, 'TXN-2025-0005'),
(6,  6,  '2025-10-28 18:02:00', 'COD',        'Completed',  1500.00, 'TXN-2025-0006'),
(7,  7,  '2025-11-05 13:42:00', 'Card',       'Completed',  4700.00, 'TXN-2025-0007'),
(8,  8,  '2025-11-18 19:06:00', 'Card',       'Completed', 42200.00, 'TXN-2025-0008'),
(9,  9,  '2025-12-08 12:16:00', 'Card',       'Refunded',   4500.00, 'TXN-2025-0009'),
(10, 10, '2025-12-22 15:52:00', 'NetBanking', 'Completed',  9800.00, 'TXN-2025-0010'),
(11, 11, '2026-01-12 10:31:00', 'UPI',        'Completed',  3870.00, 'TXN-2026-0011'),
(12, 12, '2026-01-25 17:22:00', 'UPI',        'Completed',  2800.00, 'TXN-2026-0012'),
(13, 13, '2026-02-14 11:02:00', 'Card',       'Completed', 10000.00, 'TXN-2026-0013'),
(14, 14, '2026-02-28 20:11:00', 'Wallet',     'Completed',  4300.00, 'TXN-2026-0014'),
(15, 15, '2026-03-18 13:06:00', 'Card',       'Completed', 12700.00, 'TXN-2026-0015'),
(16, 16, '2026-04-04 15:41:00', 'UPI',        'Completed',  2400.00, 'TXN-2026-0016'),
(17, 17, '2026-04-21 12:31:00', 'Card',       'Completed',  2300.00, 'TXN-2026-0017'),
-- Partial payment on Order 18 (total 6400, paid 4000 -> underpaid by 2400!)
(18, 18, '2026-05-10 14:26:00', 'Card',       'Completed',  4000.00, 'TXN-2026-0018'),
-- Failed + Pending attempt on Order 19 (total 4000, completed paid 0 -> underpaid!)
(19, 19, '2026-06-02 09:51:00', 'Card',       'Failed',     4000.00, 'TXN-2026-0019A'),
(20, 19, '2026-06-02 10:05:00', 'UPI',        'Pending',    4000.00, 'TXN-2026-0019B'),
(21, 20, '2026-06-10 16:02:00', 'UPI',        'Completed',   900.00, 'TXN-2026-0020');

INSERT INTO SHIPPERS (shipper_id, shipper_name, phone, support_email, avg_sla_days) VALUES
(1, 'BlueDart Express', '1800-102-1111', 'support@bluedart.example',  3),
(2, 'Delhivery Air',    '1800-102-2222', 'support@delhivery.example', 4),
(3, 'SwiftPost Cargo',  '1800-102-3333', 'support@swiftpost.example', 5);

-- Edge cases: late deliveries (delivered_date > promised_date) across shippers for Q18
INSERT INTO SHIPMENTS (shipment_id, order_id, shipper_id, warehouse_id, tracking_number, shipped_date, promised_date, delivered_date, shipment_status) VALUES
(1,  1,  1, 1, 'TRK-1001', '2025-08-16', '2025-08-19', '2025-08-18', 'Delivered'),
(2,  2,  2, 2, 'TRK-1002', '2025-08-26', '2025-08-30', '2025-09-02', 'Delivered'), -- LATE (3 days)
(3,  3,  1, 1, 'TRK-1003', '2025-09-13', '2025-09-16', '2025-09-16', 'Delivered'),
(4,  4,  2, 2, 'TRK-1004', '2025-09-21', '2025-09-25', '2025-09-24', 'Delivered'),
(5,  5,  3, 3, 'TRK-1005', '2025-10-21', '2025-10-26', '2025-10-30', 'Delivered'), -- LATE (4 days)
(6,  6,  3, 3, 'TRK-1006', '2025-10-29', '2025-11-03', '2025-11-06', 'Delivered'), -- LATE (3 days)
(7,  7,  1, 2, 'TRK-1007', '2025-11-06', '2025-11-09', '2025-11-11', 'Delivered'), -- LATE (2 days)
(8,  8,  1, 2, 'TRK-1008', '2025-11-19', '2025-11-22', '2025-11-21', 'Delivered'),
(9,  9,  2, 2, 'TRK-1009', '2025-12-09', '2025-12-13', '2025-12-12', 'Returned'),
(10, 10, 1, 1, 'TRK-1010', '2025-12-23', '2025-12-26', '2025-12-26', 'Delivered'),
(11, 11, 2, 2, 'TRK-1011', '2026-01-13', '2026-01-17', '2026-01-16', 'Delivered'),
(12, 12, 3, 3, 'TRK-1012', '2026-01-26', '2026-01-31', '2026-02-01', 'Delivered'), -- LATE (1 day)
(13, 13, 1, 1, 'TRK-1013', '2026-02-15', '2026-02-18', '2026-02-18', 'Delivered'),
(14, 14, 2, 1, 'TRK-1014', '2026-03-01', '2026-03-05', '2026-03-05', 'Delivered'),
(15, 15, 2, 2, 'TRK-1015', '2026-03-19', '2026-03-23', '2026-03-25', 'Delivered'), -- LATE (2 days)
(16, 16, 3, 1, 'TRK-1016', '2026-04-05', '2026-04-10', '2026-04-09', 'Delivered'),
(17, 17, 1, 2, 'TRK-1017', '2026-04-22', '2026-04-25', '2026-04-24', 'Delivered'),
(18, 18, 3, 1, 'TRK-1018', '2026-05-11', '2026-05-16', NULL,         'Delayed');

-- Edge cases: Abandoned carts (carts 1, 2, 4) & converted cart (cart 3) for Q15
INSERT INTO CART (cart_id, customer_id, cart_status, created_at, updated_at) VALUES
(1, 11, 'Abandoned', '2026-05-01 10:00:00', '2026-05-01 10:25:00'), -- Vikram (never ordered)
(2, 10, 'Abandoned', '2026-05-12 19:10:00', '2026-05-12 19:30:00'), -- Meera (never ordered)
(3, 12, 'Converted', '2026-03-18 12:30:00', '2026-03-18 13:05:00'), -- Sana
(4, 9,  'Abandoned', '2026-06-05 21:00:00', '2026-06-05 21:15:00'), -- Kabir
(5, 8,  'Active',    '2026-06-11 08:40:00', '2026-06-11 08:50:00'); -- Divya

INSERT INTO CARTITEMS (cart_item_id, cart_id, product_id, quantity, added_at) VALUES
(1, 1, 16, 1, '2026-05-01 10:05:00'), -- Smart Rowing Machine (28000)
(2, 1, 15, 2, '2026-05-01 10:20:00'), -- Cork Yoga Mat x2 (2400)
(3, 2, 10, 1, '2026-05-12 19:12:00'), -- Winter Trench Coat (6200)
(4, 2, 11, 2, '2026-05-12 19:28:00'), -- SQL Mastery Guide x2 (1500)
(5, 3, 5,  1, '2026-03-18 12:35:00'),
(6, 4, 4,  1, '2026-06-05 21:05:00'), -- 4K Webcam (5500)
(7, 5, 13, 1, '2026-06-11 08:42:00');

-- Edge cases: wishlisted items NEVER bought by that customer (Q16)
INSERT INTO WISHLIST (wishlist_id, customer_id, product_id, added_at) VALUES
(1, 1,  16, '2026-03-10 11:00:00'), -- Ankit never bought Smart Rowing Machine
(2, 2,  10, '2026-02-05 14:00:00'), -- Priya never bought Winter Trench Coat
(3, 11, 1,  '2026-04-02 18:00:00'), -- Vikram never bought UltraBook Pro 14
(4, 1,  1,  '2025-08-01 09:00:00'), -- Ankit DID buy UltraBook Pro 14 (should be excluded!)
(5, 9,  5,  '2026-05-20 12:00:00'), -- Kabir never bought Espresso Maker
(6, 10, 16, '2026-05-25 16:00:00'); -- Meera never bought Smart Rowing Machine

-- Edge cases: >= 3 reviews for products 1 (UltraBook), 5 (Espresso Maker), 11 (SQL Guide) for Q17
INSERT INTO REVIEW (review_id, product_id, customer_id, rating, review_title, review_text, review_date, is_verified_purchase) VALUES
(1,  1,  1, 5, 'Blazing fast',          'Best laptop for analytics and SQL work.',   '2025-09-01', 1),
(2,  1,  2, 5, 'Crisp display',         'Light weight with great battery life.',     '2025-12-05', 1),
(3,  1,  8, 4, 'Very solid',            'Runs cool even under heavy Docker builds.', '2026-03-10', 0),
(4,  5,  2, 5, 'Cafe quality at home',  'Rich crema every single morning.',          '2025-10-02', 1),
(5,  5,  1, 5, 'Worth every rupee',     'Heats up quickly and easy to clean.',       '2026-01-05', 1),
(6,  5,  12,4, 'Great espresso maker',  'Slightly loud pump, excellent coffee.',     '2026-04-01', 1),
(7,  11, 1, 5, 'Interview lifesaver',   'Clear explanations of window functions.',   '2025-09-05', 1),
(8,  11, 9, 4, 'Concise and practical', 'Great JOIN and CTE examples.',              '2025-10-01', 1),
(9,  11, 2, 5, 'Must-read SQL book',    'Covers indexing and EXPLAIN thoroughly.',   '2026-05-02', 1),
(10, 2,  5, 2, 'Tight clamping force',  'Uncomfortable after 45 minutes.',           '2025-12-15', 1),
(11, 8,  3, 4, 'Warm and soft',         'Good fit for winter travel.',               '2026-02-10', 1);

INSERT INTO RETURNS (return_id, order_id, product_id, quantity, return_reason, return_date, return_status) VALUES
(1, 9,  2,  1, 'Comfort issue / too tight',     '2025-12-18', 'Received'),
(2, 13, 4,  1, 'Defective autofocus lens',      '2026-02-22', 'Approved'),
(3, 15, 2,  1, 'Left earcup static noise',      '2026-03-30', 'Received'),
(4, 16, 15, 1, 'Received wrong color',          '2026-04-14', 'Requested');

INSERT INTO REFUNDS (refund_id, return_id, payment_id, refund_amount, refund_date, refund_method, refund_status) VALUES
(1, 1, 9,  4500.00, '2025-12-20', 'Original',     'Processed'),
(2, 2, 13, 5000.00, '2026-02-25', 'Original',     'Processed'),
(3, 3, 15, 4500.00, '2026-04-02', 'StoreCredit',  'Processed'),
(4, 4, 16, 1200.00, '2026-04-16', 'Original',     'Pending');

INSERT INTO AUDITLOGS (log_id, table_name, record_id, action_type, changed_by, old_value, new_value, changed_at) VALUES
(1, 'EMPLOYEES', '3',  'UPDATE', 'hr_admin',     '{"salary": 128000.00}',       '{"salary": 140000.00}',       '2025-04-01 09:30:00'),
(2, 'ORDERS',    '9',  'UPDATE', 'returns_bot',  '{"order_status": "Delivered"}','{"order_status": "Returned"}', '2025-12-18 14:05:00'),
(3, 'PAYMENTS',  '18', 'INSERT', 'billing_svc',  NULL,                           '{"order_id": 18, "amount": 4000.00, "status": "Completed"}', '2026-05-10 14:26:00'),
(4, 'PRODUCTS',  '1',  'UPDATE', 'pricing_mgr',  '{"unit_price": 44000.00}',     '{"unit_price": 42000.00}',     '2025-07-01 11:00:00'),
(5, 'INVENTORY', '5',  'UPDATE', 'wms_sync',     '{"quantity_on_hand": 2}',      '{"quantity_on_hand": 0}',      '2026-03-15 17:45:00');
