-- Write your query below
WITH cte AS (
    SELECT customer_id,
        SUM(CASE WHEN product_name = 'A' THEN 1 ELSE 0 END) AS product_A,
        SUM(CASE WHEN product_name = 'B' THEN 1 ELSE 0 END) AS product_B,
        SUM(CASE WHEN product_name = 'C' THEN 1 ELSE 0 END) AS product_C
    FROM orders
    GROUP BY customer_id
)
SELECT cu.customer_id, cu.customer_name
FROM cte ct
INNER JOIN customers cu
ON ct.customer_id = cu.customer_id
WHERE ct.product_A > 0 AND ct.product_B > 0 AND ct.product_C = 0
ORDER BY cu.customer_name