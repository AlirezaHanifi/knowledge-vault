-- Silver: one row per real payment. Rebuilt from Bronze on every run.
DELETE FROM silver_payments;

INSERT INTO silver_payments (id, customer_id, amount, paid_at)
SELECT DISTINCT id, customer_id, amount, paid_at
FROM bronze_payments;
