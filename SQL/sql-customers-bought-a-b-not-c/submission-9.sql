-- Write your query below
WITH cte AS (
    SELECT 
        customer_id,
        SUM(CASE WHEN product_name = 'A' THEN 1 ELSE 0 END) as products_A,
        SUM(CASE WHEN product_name = 'B' THEN 1 ELSE 0 END) as products_B,
        SUM(CASE WHEN product_name = 'C' THEN 1 ELSE 0 END) as products_C
    FROM orders
    GROUP BY customer_id
)
SELECT 
    ct.customer_id, 
    c.customer_name
FROM customers c
INNER JOIN cte ct ON c.customer_id = ct.customer_id
WHERE products_A >= 1 AND products_B >= 1 AND products_C = 0
ORDER BY c.customer_name
