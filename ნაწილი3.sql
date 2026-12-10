--ნაწილი ტრი
UPDATE books
SET year = 2015
WHERE id = 7
RETURNING id, title, year;


SELECT id, title, year, price
FROM books
WHERE year < 1980
ORDER BY id;


UPDATE books
SET price = ROUND(price * 0.90, 2)
WHERE year < 1980
RETURNING title, price;


SELECT id, title, price, in_stock
FROM books
WHERE id = 6;


UPDATE books
SET in_stock = TRUE,
    price = 70.00
WHERE id = 6
RETURNING *;