-- Step 2: type 2, a new row for each version (pp. 150-153). A filled copy.
-- product_change(sku, department, package, change_date): the latest state the source sent.
-- sales_stage(sale_id, sale_date, sku, amount): new sales, not yet in sales_fact.
-- Both date columns of a version are inclusive, as in Figure 5-6 (p. 151).

-- a) Expire the current row.
UPDATE product_dim
SET row_expiration = date(c.change_date, '-1 day'),
    current_flag = 'Expired'
FROM product_change AS c
WHERE c.sku = product_dim.sku
  AND product_dim.current_flag = 'Current'
  AND product_dim.row_effective < c.change_date
  AND (c.department <> product_dim.department OR c.package <> product_dim.package);

-- b) Insert the new version for every product that has no current row now.
--    product_key is left out, so SQLite hands out a new surrogate key.
INSERT INTO product_dim
  (sku, product_name, department, package, introduced, row_effective, row_expiration, current_flag)
SELECT c.sku, d.product_name, c.department, c.package, d.introduced, c.change_date, '9999-12-31', 'Current'
FROM product_change AS c
JOIN product_dim AS d
  ON d.product_key = (SELECT max(product_key) FROM product_dim WHERE sku = c.sku)
WHERE NOT EXISTS (SELECT 1 FROM product_dim AS now WHERE now.sku = c.sku AND now.current_flag = 'Current');

-- c) Load the facts with the surrogate key.
INSERT INTO sales_fact (sale_id, sale_date, product_key, amount)
SELECT s.sale_id, s.sale_date, d.product_key, s.amount
FROM sales_stage AS s
JOIN product_dim AS d
  ON d.sku = s.sku
 AND s.sale_date BETWEEN d.row_effective AND d.row_expiration
WHERE s.sale_id NOT IN (SELECT sale_id FROM sales_fact);
