-- Remove global uniqueness constraints
ALTER TABLE recipients
DROP CONSTRAINT uq_recipients_national_id;

ALTER TABLE recipients
DROP CONSTRAINT uq_recipients_phone_number;

-- Enforce uniqueness per customer instead
ALTER TABLE recipients
ADD CONSTRAINT uq_recipient_customer_national_id
UNIQUE (customer_id, national_id);

ALTER TABLE recipients
ADD CONSTRAINT uq_recipient_customer_phone
UNIQUE (customer_id, phone_number);