-- Write your query below

SELECT s.name
FROM sales_person s
    LEFT JOIN orders o ON o.sales_id=s.sales_id
    LEFT JOIN company c ON c.com_id=o.com_id
GROUP BY s.name, s.sales_id
HAVING SUM(CASE WHEN c.name='CRIMSON' THEN 1 ELSE 0 END) = 0;