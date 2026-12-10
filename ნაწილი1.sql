-- ნაწილი აძინ
DROP TABLE IF EXISTS books;

CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    year SMALLINT,
    price NUMERIC(6, 2) NOT NULL,
    in_stock BOOLEAN NOT NULL DEFAULT TRUE
);