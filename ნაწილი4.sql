--ნაწილი ჩიტირ
SELECT id, title, in_stock
FROM books
WHERE in_stock = FALSE;


DELETE FROM books
WHERE in_stock = FALSE
RETURNING id, title;


SELECT id, title, year, price, in_stock
FROM books
ORDER BY id;