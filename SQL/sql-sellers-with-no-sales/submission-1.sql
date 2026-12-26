-- Write your query below

SELECT seller_name
FROM seller
WHERE seller_id NOT IN (SELECT seller_id FROM orders WHERE DATE_PART('year', sale_date)=2020)
ORDER BY seller_name;
