-- Step 1: type 1, overwrite (p. 149). Complete: read it, run it, nothing to write.
-- product_change(sku, department, package, change_date) is what the source sent.

UPDATE product_dim                          -- same row, same surrogate key
SET department = c.department,              -- the old value is gone for good
    package = c.package
FROM product_change AS c
WHERE c.sku = product_dim.sku;              -- matched on the natural key

-- sales_fact is not touched: last year's sales still point at these rows,
-- so last year's report now speaks today's department names (p. 150).
