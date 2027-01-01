-- Step 3: one solution, not the only one.

-- The new version starts on the late date and inherits the rest of the covering range.
INSERT INTO product_dim
  (sku, product_name, department, package, introduced, row_effective, row_expiration, current_flag)
SELECT d.sku, d.product_name, c.department, d.package, d.introduced, c.effective_date, d.row_expiration, d.current_flag
FROM late_change AS c
JOIN product_dim AS d
  ON d.sku = c.sku AND c.effective_date BETWEEN d.row_effective AND d.row_expiration
WHERE c.department <> d.department;

-- The covering version now ends the day before.
UPDATE product_dim
SET row_expiration = date(c.effective_date, '-1 day'), current_flag = 'Expired'
FROM late_change AS c
WHERE c.sku = product_dim.sku
  AND c.effective_date > product_dim.row_effective
  AND c.effective_date <= product_dim.row_expiration
  AND c.department <> product_dim.department;

-- Later versions that still carried the old department take the new one (p. 479).
UPDATE product_dim
SET department = c.department
FROM late_change AS c
JOIN product_dim AS before
  ON before.sku = c.sku AND before.row_expiration = date(c.effective_date, '-1 day')
WHERE c.sku = product_dim.sku
  AND product_dim.row_effective > c.effective_date
  AND product_dim.department = before.department;

-- Restate the facts that now fall in another version (p. 67).
UPDATE sales_fact
SET product_key = d.product_key
FROM product_dim AS old
JOIN product_dim AS d ON d.sku = old.sku
WHERE old.product_key = sales_fact.product_key
  AND sales_fact.sale_date BETWEEN d.row_effective AND d.row_expiration;

-- Type 1 on every version of the product (p. 153).
UPDATE product_dim
SET introduced = c.introduced
FROM intro_correction AS c
WHERE c.sku = product_dim.sku;
