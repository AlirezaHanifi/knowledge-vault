-- Silver: the customer dimension. Rebuilt from Bronze on every run.
DELETE FROM silver_customers;

INSERT INTO silver_customers (customer_id, segment, valid_from, valid_to)
SELECT customer_id, segment, '0000', '9999'
FROM (
  SELECT customer_id, segment,
         row_number() OVER (PARTITION BY customer_id ORDER BY update_date DESC) AS newest
  FROM bronze_customers
)
WHERE newest = 1;
