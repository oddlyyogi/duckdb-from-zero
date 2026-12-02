INSERT INTO products
SELECT product_id, name, category,
       replace(price, ' EUR', '')::DECIMAL(10, 2)
FROM read_csv('data/raw/products.csv', delim = ';');

INSERT INTO customers
SELECT customer_id, name, email, signup_date, loyalty_tier,
       address.city, address.country
FROM read_json('data/raw/customers.json');


-- the nightly export: two date formats, and 'N/A' means no discount
INSERT INTO orders BY NAME
SELECT order_id, customer_id, product_id, quantity, unit_price,
       discount, status,
       try_strptime(ordered_at, ['%Y-%m-%d %H:%M:%S', '%d/%m/%Y %H:%M'])
         AS ordered_at
FROM read_csv('data/raw/orders.csv', nullstr = ['', 'N/A']);

-- late monthly exports: their columns drift, so match them by name
INSERT INTO orders BY NAME
SELECT * FROM read_csv('data/raw/exports/*.csv', union_by_name = true);

-- German stores: an old system that writes Latin-1
CREATE TABLE stores_de AS
FROM read_csv('data/raw/stores_de.csv', encoding = 'latin-1');

SELECT (FROM orders SELECT count(*)) AS orders,
       (FROM customers SELECT count(*)) AS customers,
       (FROM orders SELECT count(*) WHERE channel IS NOT NULL)
         AS with_channel;
