-- Copy the warehouse's current stock levels into shopduck.
-- Not part of build.py: the build must run anywhere,
-- and the warehouse is only reachable from here.
ATTACH 'dbname=warehouse' AS wh (TYPE postgres, READ_ONLY);

CREATE OR REPLACE TABLE stock AS
SELECT product_id, on_hand, warehouse, counted_at
FROM wh.stock;

DETACH wh;
SELECT count(*) AS products, sum(on_hand) AS units FROM stock;
