-- Data checks: each query prints ok, or stops with an error.
-- Run after the build: duckdb -readonly shopduck.duckdb -f sql/checks.sql

SELECT CASE WHEN count(*) = 0 THEN 'ok: reviews match their orders'
       ELSE error(format('{} reviews name another product', count(*)))
       END AS reviews
FROM reviews r JOIN orders o USING (order_id)
WHERE r.product_id <> o.product_id;

-- no discount is normal (N/A in the export); a huge one is not
SELECT CASE WHEN max(discount) <= 0.5 THEN 'ok: discounts up to 50%'
       ELSE error(format('a discount of {} is too high', max(discount)))
       END AS discounts
FROM orders;

SELECT CASE WHEN max(ordered_at) <= now() THEN 'ok: no future orders'
       ELSE error('an order is dated ' || max(ordered_at))
       END AS dates
FROM orders;
