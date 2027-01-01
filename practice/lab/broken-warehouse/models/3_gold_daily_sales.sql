-- Gold: sales per day and customer segment. Each run adds the day it is run for (:run_day).
INSERT INTO gold_daily_sales (day, segment, payments, amount)
SELECT date(p.paid_at), c.segment, count(*), sum(p.amount)
FROM silver_payments AS p
JOIN silver_customers AS c ON c.customer_id = p.customer_id
WHERE date(p.paid_at) = :run_day
GROUP BY 1, 2;
