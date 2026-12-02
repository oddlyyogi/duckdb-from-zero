SET enable_profiling = 'json';
SET profiling_output = 'profile.json';
SET tracked_metrics = ['query.sql', 'query.total_time',
                       'system.peak_buffer_memory'];
SELECT count(*) AS customers FROM (
  SELECT customer_id, sum(quantity * unit_price) AS revenue
  FROM orders WHERE ordered_at >= TIMESTAMP '2026-11-01'
  GROUP BY ALL);
