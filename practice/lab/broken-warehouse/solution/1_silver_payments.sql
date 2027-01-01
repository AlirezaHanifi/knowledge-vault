-- Silver: one row per real payment. Rebuilt from Bronze on every run.
DELETE FROM silver_payments;

INSERT INTO silver_payments (id, customer_id, amount, paid_at)
SELECT id, customer_id, amount, paid_at
FROM (
  SELECT *, row_number() OVER (PARTITION BY id ORDER BY update_date DESC, loaded_on DESC) AS newest
  FROM bronze_payments
)
WHERE newest = 1                                        -- the newest version, not every distinct one
  AND id IN (SELECT id FROM source_payment_keys);       -- the cursor never hears of a hard delete
