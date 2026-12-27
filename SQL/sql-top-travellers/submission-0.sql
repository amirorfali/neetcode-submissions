-- Write your query below

SELECT u.name, COALESCE((SELECT SUM(r.distance) FROM rides r WHERE r.user_id = u.id), 0) AS travelled_distance
FROM users u
ORDER BY travelled_distance DESC, name;
