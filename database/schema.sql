

-- ==========================================
-- WIREMIT TRANSFER SERVICE
-- Database Schema
-- ==========================================

-- 1. CUSTOMERS TABLE
CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    national_id VARCHAR(30) UNIQUE NOT NULL,
    phone_number VARCHAR(20) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- 2. RECIPIENTS TABLE
CREATE TABLE IF NOT EXISTS recipients (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    national_id VARCHAR(30) NOT NULL,
    phone_number VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_recipient_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(id)
        ON DELETE CASCADE,

    CONSTRAINT uq_recipient_customer_national_id
        UNIQUE (customer_id, national_id),

    CONSTRAINT uq_recipient_customer_phone
        UNIQUE (customer_id, phone_number),

    CONSTRAINT uq_recipient_customer_id
        UNIQUE (customer_id, id)
);


-- 3. TRANSFERS TABLE
CREATE TABLE IF NOT EXISTS transfers (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    recipient_id INTEGER NOT NULL,
    amount NUMERIC(10, 2) NOT NULL,
    fee NUMERIC(10, 2) NOT NULL,
    total NUMERIC(10, 2) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_transfer_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(id),

    CONSTRAINT fk_transfer_recipient
        FOREIGN KEY (customer_id, recipient_id)
        REFERENCES recipients(customer_id, id),

    CONSTRAINT chk_transfer_amount
        CHECK (amount BETWEEN 10 AND 1000),

    CONSTRAINT chk_transfer_fee
        CHECK (fee >= 2),

    CONSTRAINT chk_transfer_total
        CHECK (total = amount + fee),

    CONSTRAINT chk_transfer_status
        CHECK (status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED'))
);
