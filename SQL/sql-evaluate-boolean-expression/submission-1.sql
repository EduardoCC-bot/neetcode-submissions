-- Write your query below
SELECT 
    e.left_operand,
    e.operator,
    e.right_operand,
    CASE 
     WHEN operator = '>' AND lv.value > rv.value THEN 'true'
     WHEN operator = '<' AND lv.value < rv.value THEN 'true'
     WHEN operator = '=' AND lv.value = rv.value THEN 'true'
    ELSE 'false'
    END AS Value
FROM expressions e
JOIN variables lv ON e.left_operand = lv.name
JOIN variables rv ON e.right_operand = rv.name

