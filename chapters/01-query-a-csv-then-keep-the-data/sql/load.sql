INSERT INTO products
SELECT product_id, name, category,
       replace(price, ' EUR', '')::DECIMAL(10, 2)
FROM read_csv('data/raw/products.csv', delim = ';');

INSERT INTO orders
SELECT * FROM read_csv('data/raw/orders.csv');

SELECT count(*) AS orders FROM orders;
