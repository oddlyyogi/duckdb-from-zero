CREATE TABLE IF NOT EXISTS order_audit (
  changed_at TIMESTAMP, order_id BIGINT,
  old_status VARCHAR, new_status VARCHAR
);

CREATE OR REPLACE TRIGGER orders_status_audit AFTER UPDATE ON orders
REFERENCING OLD TABLE AS old_rows NEW TABLE AS new_rows
FOR EACH STATEMENT
INSERT INTO order_audit
SELECT now(), n.order_id, o.status, n.status
FROM old_rows o JOIN new_rows n USING (order_id)
WHERE o.status <> n.status;
