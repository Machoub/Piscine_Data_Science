ALTER TABLE customers
ADD category_id bigint,
ADD category_code VARCHAR(255),
ADD brand VARCHAR(255);

UPDATE customers c
SET 
    category_id = i.category_id,
    category_code = i.category_code,
    brand = i.brand
FROM (
    SELECT product_id,
           COALESCE(MAX(category_id), null)   AS category_id,
           COALESCE(MAX(category_code), null) AS category_code,
           COALESCE(MAX(brand), null)         AS brand
    FROM item
    GROUP BY product_id
) i
WHERE c.product_id = i.product_id;