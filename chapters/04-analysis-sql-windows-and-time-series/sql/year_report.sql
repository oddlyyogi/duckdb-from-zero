SET VARIABLE report_year = 2025;

SELECT $report_year AS report_year,
       count(*) AS orders,
       sum(quantity * unit_price) AS revenue
FROM orders
WHERE year(ordered_at) = $report_year;

PREPARE orders_in AS
SELECT count(*) AS n FROM orders WHERE year(ordered_at) = $report_year;
EXECUTE orders_in;
EXECUTE orders_in(report_year := 2026);
