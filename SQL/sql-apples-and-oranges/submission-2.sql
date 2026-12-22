-- Write your query below
with cte as (
    SELECT 
        sale_date,
        SUM (
            CASE WHEN fruit = 'apples' THEN sold_num ELSE 0 END
        ) AS total_apples, 
        SUM (
            CASE WHEN fruit = 'oranges' THEN sold_num ELSE 0 END
        ) AS total_oranges
    FROM sales
    GROUP BY sale_date
)
SELECT 
    sale_date, 
    (total_apples - total_oranges) as diff
FROM cte
ORDER BY 1
