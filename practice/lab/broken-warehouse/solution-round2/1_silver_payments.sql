-- Silver: one row per real payment. Rebuilt from Bronze on every run.
-- A missing key is a deletion only when the list is whole, and what was learned on a good night is kept.
INSERT INTO silver_deleted_payments (id, seen_on)
SELECT DISTINCT id, :run_day FROM bronze_payments
WHERE (SELECT count(*) FROM source_payment_keys) = (SELECT keys FROM source_key_count)
  AND id NOT IN (SELECT id FROM source_payment_keys)
  AND id NOT IN (SELECT id FROM silver_deleted_payments);

DELETE FROM silver_deleted_payments WHERE id IN (SELECT id FROM source_payment_keys);   -- it came back

DELETE FROM silver_payments;

INSERT INTO silver_payments (id, customer_id, amount, paid_at)
SELECT id, customer_id, amount, paid_at
FROM (
  SELECT *, row_number() OVER (PARTITION BY id ORDER BY update_date DESC, loaded_on DESC) AS newest
  FROM bronze_payments
)
WHERE newest = 1
  AND id NOT IN (SELECT id FROM silver_deleted_payments);
