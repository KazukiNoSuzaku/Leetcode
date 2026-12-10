-- Author: Kaustav Ghosh
-- Problem: Drop Type 1 Orders for Customers With Type 0 Orders
-- Approach: Whether a row survives depends not on the row alone but on whether its customer placed any order of the first type anywhere in the table, so that set of customers is gathered once and each row is then judged against it. A row of the first type is always reported, and a row of the second type is reported only when its customer is absent from that set. Expressing the second condition as a correlated absence test rather than a join avoids duplicating a row when its customer has several qualifying orders, which a join against the raw table would do.

WITH customers_with_type_zero AS (
    SELECT DISTINCT customer_id
    FROM Orders
    WHERE order_type = 0
)
SELECT o.order_id, o.customer_id, o.order_type
FROM Orders AS o
WHERE o.order_type = 0
   OR NOT EXISTS (
        SELECT 1
        FROM customers_with_type_zero AS c
        WHERE c.customer_id = o.customer_id
   );
