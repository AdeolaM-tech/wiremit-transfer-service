
ALTER TABLE recipients
ADD COLUMN national_id VARCHAR(30);

ALTER TABLE recipients
ADD COLUMN phone_number VARCHAR(20);

UPDATE recipients
SET national_id = 'TEST-RNID-001',
    phone_number = '+263771000001'
WHERE id = 1;

UPDATE recipients
SET national_id = 'TEST-RNID-002',
    phone_number = '+263771000002'
WHERE id = 2;

UPDATE recipients
SET national_id = 'TEST-RNID-003',
    phone_number = '+263771000003'
WHERE id = 3;

UPDATE recipients
SET national_id = 'TEST-RNID-004',
    phone_number = '+263771000004'
WHERE id = 4;

ALTER TABLE recipients
ALTER COLUMN national_id SET NOT NULL;

ALTER TABLE recipients
ALTER COLUMN phone_number SET NOT NULL;

ALTER TABLE recipients
ADD CONSTRAINT uq_recipients_national_id UNIQUE (national_id);

ALTER TABLE recipients
ADD CONSTRAINT uq_recipients_phone_number UNIQUE (phone_number);

ALTER TABLE recipients
DROP COLUMN email;
