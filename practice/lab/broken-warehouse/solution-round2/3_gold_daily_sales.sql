-- Gold: sales per day and customer segment. Each run rebuilds every open month it could have changed.
CREATE TEMP TABLE IF NOT EXISTS touched_months (month TEXT);
DELETE FROM touched_months;

INSERT INTO touched_months
SELECT DISTINCT substr(paid_at, 1, 7) FROM bronze_payments
WHERE (loaded_on = :run_day OR id IN (SELECT id FROM silver_deleted_payments WHERE seen_on = :run_day))
  AND substr(paid_at, 1, 7) NOT IN (SELECT month FROM closed_months);   -- Bronze cannot rebuild these

DELETE FROM gold_daily_sales WHERE substr(day, 1, 7) IN (SELECT month FROM touched_months);

INSERT INTO gold_daily_sales (day, segment, payments, amount)
SELECT date(p.paid_at), c.segment, count(*), sum(p.amount)
FROM silver_payments AS p
JOIN silver_customers AS c
  ON c.customer_id = p.customer_id AND p.paid_at >= c.valid_from AND p.paid_at < c.valid_to
WHERE substr(p.paid_at, 1, 7) IN (SELECT month FROM touched_months)
GROUP BY 1, 2;

-- What came too late for a closed month is not lost: finance decides on it, as an adjustment in an open month.
DELETE FROM gold_after_close;

INSERT INTO gold_after_close (id, day, amount)
SELECT id, date(paid_at), amount FROM silver_payments
WHERE substr(paid_at, 1, 7) IN (SELECT month FROM closed_months);
