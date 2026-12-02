-- Copy the shop's tables into a DuckLake: one catalog file,
-- plus Parquet files for the data. Run it after build.py.
ATTACH 'ducklake:shop.ducklake' AS lake (DATA_PATH 'lake_files/');

BEGIN;
CREATE OR REPLACE TABLE lake.products AS FROM products;
CREATE OR REPLACE TABLE lake.customers AS FROM customers;
-- DuckLake has no ENUM type, so the status is stored as text
CREATE OR REPLACE TABLE lake.orders PARTITIONED BY (year(ordered_at)) AS
SELECT * REPLACE (status::VARCHAR AS status) FROM orders;
CALL lake.set_commit_message('shopduck', 'load from shopduck.duckdb');
COMMIT;

SELECT (FROM lake.orders SELECT count(*)) AS orders,
       (FROM lake.customers SELECT count(*)) AS customers,
       (FROM lake.products SELECT count(*)) AS products;
