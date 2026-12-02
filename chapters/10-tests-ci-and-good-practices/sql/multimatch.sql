CREATE TEMP TABLE t AS SELECT * FROM (VALUES (1, 0), (2, 0)) v(id, val);
CREATE TEMP TABLE s AS
  SELECT * FROM (VALUES (1, 10), (1, 20), (1, 30), (2, 5)) v(id, val);
UPDATE t SET val = t.val + s.val FROM s WHERE t.id = s.id;
SELECT * FROM t ORDER BY id;
