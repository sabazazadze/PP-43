--ნაწილი დვა
INSERT INTO books (title, author, year, price, in_stock)
VALUES
    ('ვეფხისტყაოსანი', 'შოთა რუსთაველი', 1966, 25.00, TRUE),
    ('დათა თუთაშხია', 'ჭაბუა ამირეჯიბი', 1975, 32.50, TRUE),
    ('მთვარის მოტაცება', 'კონსტანტინე გამსახურდია', 1935, 28.90, FALSE),
    ('ჯაყოს ხიზნები', 'მიხეილ ჯავახიშვილი', 1925, 18.00, TRUE),
    ('Clean Code', 'Robert C. Martin', 2008, 89.99, TRUE),
    ('Python Crash Course', 'Eric Matthes', 2019, 75.50, FALSE);


INSERT INTO books (title, author, price)
VALUES ('Fluent Python', 'Luciano Ramalho', 95.00)
RETURNING id, year, in_stock;


SELECT id, title, author, year, price, in_stock
FROM books
ORDER BY year;