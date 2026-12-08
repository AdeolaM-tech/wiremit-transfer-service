
-- Add the new customer fields
ALTER TABLE customers
ADD COLUMN national_id VARCHAR(30);

ALTER TABLE customers
ADD COLUMN phone_number VARCHAR(20);

-- Give existing demonstration customers temporary test values
UPDATE customers
SET national_id = 'TEST-NID-001',
    phone_number = 'TEST-PHONE-001'
WHERE id = 1;

UPDATE customers
SET national_id = 'TEST-NID-002',
    phone_number = 'TEST-PHONE-002'
WHERE id = 2;

UPDATE customers
SET national_id = 'TEST-NID-003',
    phone_number = 'TEST-PHONE-003'
WHERE id = 3;

-- Make the new fields mandatory and unique
ALTER TABLE customers
ALTER COLUMN national_id SET NOT NULL;

ALTER TABLE customers
ALTER COLUMN phone_number SET NOT NULL;

ALTER TABLE customers
ADD CONSTRAINT uq_customers_national_id UNIQUE (national_id);

ALTER TABLE customers
ADD CONSTRAINT uq_customers_phone_number UNIQUE (phone_number);

-- Remove email because we are replacing it
ALTER TABLE customers
DROP COLUMN email;
