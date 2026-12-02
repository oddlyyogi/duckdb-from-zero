-- export: Parquet files other teams and tools can read

COPY (SELECT *, year(ordered_at) AS year, month(ordered_at) AS month
      FROM orders)
TO 'lake/orders_by_month'
  (FORMAT parquet, COMPRESSION zstd, PARTITION_BY (year, month),
   OVERWRITE);

COPY (FROM orders ORDER BY ordered_at)
TO 'lake/orders_sorted.parquet' (FORMAT parquet, COMPRESSION zstd);

COPY products TO 'lake/products.parquet'
  (FORMAT parquet, COMPRESSION zstd);
COPY customers TO 'lake/customers.parquet'
  (FORMAT parquet, COMPRESSION zstd);

COPY reviews TO 'lake/reviews.parquet' (FORMAT parquet, COMPRESSION zstd);
COPY (FROM events SELECT * REPLACE (payload::JSON AS payload))
TO 'lake/events.json';
