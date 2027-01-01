-- Step 1: type 1, overwrite (p. 149). The same file as steps/1_type1.sql.

UPDATE product_dim
SET department = c.department,
    package = c.package
FROM product_change AS c
WHERE c.sku = product_dim.sku;
