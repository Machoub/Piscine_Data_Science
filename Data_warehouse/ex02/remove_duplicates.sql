CREATE TABLE customers_tmp AS
SELECT event_time, event_type, product_id, price, user_id, user_session
FROM (
    SELECT *,
           LAG(event_time) OVER (
               PARTITION BY event_type, product_id, price, user_id, user_session
               ORDER BY event_time
           ) AS prev_time
    FROM customers
) t
WHERE prev_time IS NULL
   OR event_time - prev_time > INTERVAL '1 second';

DROP TABLE customers;
ALTER TABLE customers_tmp RENAME TO customers;