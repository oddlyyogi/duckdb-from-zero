-- reports: shared calculations and views

CREATE OR REPLACE MACRO net_value(price, qty, disc) AS
  price * qty * (1 - coalesce(disc, 0));

CREATE OR REPLACE VIEW order_lines AS
FROM orders JOIN products USING (product_id)
SELECT order_id, customer_id, category, ordered_at, status,
       net_value(unit_price, quantity, discount) AS net;

CREATE OR REPLACE MACRO top_customers(n) AS TABLE
FROM order_lines
SELECT customer_id, round(sum(net), 2) AS spend
WHERE status = 'delivered'
GROUP BY ALL ORDER BY spend DESC LIMIT n;
