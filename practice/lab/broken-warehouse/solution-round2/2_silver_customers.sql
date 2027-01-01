-- Silver: the customer dimension, one row per version. Rebuilt from Bronze on every run.
DELETE FROM silver_customers;

INSERT INTO silver_customers (customer_id, segment, valid_from, valid_to)
SELECT customer_id, segment,
       CASE WHEN lag(update_date) OVER w IS NULL THEN '0000' ELSE update_date END,
       coalesce(lead(update_date) OVER w, '9999')
FROM (SELECT DISTINCT customer_id, segment, update_date FROM bronze_customers)
WINDOW w AS (PARTITION BY customer_id ORDER BY update_date);
