
-- ==========================================
-- WIREMIT TRANSFER SERVICE
-- REQUIRED SQL QUERIES
-- ==========================================


-- QUERY 1:
-- Find pending transfers older than one hour.
-- Include customer and recipient names.

SELECT
    t.id AS transfer_id,
    c.full_name AS customer_name,
    r.full_name AS recipient_name,
    t.amount,
    t.fee,
    t.total,
    t.created_at
FROM transfers t
JOIN customers c ON t.customer_id = c.id
JOIN recipients r ON t.recipient_id = r.id
WHERE
    t.status = 'PENDING'
    AND t.created_at < CURRENT_TIMESTAMP - INTERVAL '1 hour'
ORDER BY t.created_at ASC;


-- QUERY 2:
-- Calculate total transfer amounts and total fees
-- per customer for the current month.
-- Display highest transfer amount first.

SELECT
    c.id AS customer_id,
    c.full_name AS customer_name,
    SUM(t.amount) AS total_transfer_amount,
    SUM(t.fee) AS total_fees
FROM customers c
JOIN transfers t ON c.id = t.customer_id
WHERE
    t.created_at >= DATE_TRUNC('month', CURRENT_DATE)
    AND t.created_at < DATE_TRUNC('month', CURRENT_DATE) + INTERVAL '1 month'
GROUP BY c.id, c.full_name
ORDER BY total_transfer_amount DESC;


-- QUERY 3:
-- Find customers who have never sent a transfer.

SELECT
    c.id,
    c.full_name,
    c.email
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM transfers t
    WHERE t.customer_id = c.id
);
