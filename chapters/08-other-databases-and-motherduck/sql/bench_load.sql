CREATE OR REPLACE TABLE orders AS
SELECT order_id::BIGINT AS order_id,
       customer_id::INTEGER AS customer_id,
       product_id::INTEGER AS product_id,
       quantity::INTEGER AS quantity,
       unit_price::DECIMAL(10, 2) AS unit_price, status,
       try_strptime(ordered_at, ['%Y-%m-%d %H:%M:%S', '%d/%m/%Y %H:%M'])
         AS ordered_at
FROM read_csv('data/bench/orders.csv', all_varchar = true);

SELECT count(*) AS orders FROM orders;
