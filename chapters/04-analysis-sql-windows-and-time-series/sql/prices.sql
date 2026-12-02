CREATE OR REPLACE TABLE price_history (
  product_id INTEGER,
  valid_from TIMESTAMP,
  list_price DECIMAL(10, 2)
);

INSERT INTO price_history VALUES
  (7, '2025-01-01', 19.99),
  (7, '2025-06-01', 17.49),
  (7, '2026-01-01', 21.00);
