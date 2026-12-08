

-- ==========================================
-- WIREMIT TRANSFER SERVICE
-- Sample Data
-- ==========================================

-- 1. CUSTOMERS
INSERT INTO customers (full_name, national_id, phone_number) VALUES
('Tendai Moyo', 'TEST-NID-001', '+263771000001'),
('Rudo Ndlovu', 'TEST-NID-002', '+263771000002'),
('Brian Chirwa', 'TEST-NID-003', '+263771000003');

-- 2. RECIPIENTS
INSERT INTO recipients
(customer_id, full_name, national_id, phone_number)
VALUES
(1, 'Sarah Dube', 'TEST-RNID-001', '+263772000001'),
(1, 'John Banda', 'TEST-RNID-002', '+263772000002'),
(2, 'Grace Phiri', 'TEST-RNID-003', '+263772000003'),
(3, 'Peter Nkomo', 'TEST-RNID-004', '+263772000004');

-- 3. TRANSFERS
INSERT INTO transfers
(customer_id, recipient_id, amount, fee, total, status, created_at)
VALUES

-- Tendai's transfers
(1, 1, 100.00, 3.00, 103.00, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '3 hours'),
(1, 2, 50.00, 2.00, 52.00, 'PAID', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(1, 1, 200.00, 6.00, 206.00, 'FAILED', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(1, 2, 10.00, 2.00, 12.00, 'CANCELLED', CURRENT_TIMESTAMP - INTERVAL '5 days'),
(1, 1, 500.00, 15.00, 515.00, 'PAID', CURRENT_TIMESTAMP - INTERVAL '4 days'),
(1, 2, 75.00, 2.25, 77.25, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '30 minutes'),

-- Rudo's transfers
(2, 3, 150.00, 4.50, 154.50, 'PENDING', CURRENT_TIMESTAMP - INTERVAL '4 hours'),
(2, 3, 300.00, 9.00, 309.00, 'PAID', CURRENT_TIMESTAMP - INTERVAL '6 days'),
(2, 3, 25.00, 2.00, 27.00, 'FAILED', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(2, 3, 1000.00, 30.00, 1030.00, 'PAID', CURRENT_TIMESTAMP - INTERVAL '1 day');
