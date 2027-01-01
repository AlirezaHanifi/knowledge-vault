-- Gold: sales per day and customer segment. Each run rebuilds every month it could have changed.
-- SQLite has no partitions: DELETE and INSERT in one transaction stand in for REPLACE PARTITION.
CREATE TEMP TABLE IF NOT EXISTS touched_months (month TEXT);
DELETE FROM touched_months;

INSERT INTO touched_months
SELECT DISTINCT substr(paid_at, 1, 7) FROM bronze_payments
WHERE loaded_on = :run_day                              -- new, corrected and late rows
   OR id NOT IN (SELECT id FROM source_payment_keys);   -- rows that have gone from the source

DELETE FROM gold_daily_sales WHERE substr(day, 1, 7) IN (SELECT month FROM touched_months);

INSERT INTO gold_daily_sales (day, segment, payments, amount)
SELECT date(p.paid_at), c.segment, count(*), sum(p.amount)
FROM silver_payments AS p
JOIN silver_customers AS c
  ON c.customer_id = p.customer_id AND p.paid_at >= c.valid_from AND p.paid_at < c.valid_to
WHERE substr(p.paid_at, 1, 7) IN (SELECT month FROM touched_months)
GROUP BY 1, 2;
