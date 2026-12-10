-- Author: Kaustav Ghosh
-- Problem: The Number of Rich Customers
-- Approach: The question counts customers rather than bills, so a customer with several large bills must still be counted once, which is exactly what counting distinct customer identifiers does. Filtering to bills above the threshold first means only the qualifying rows reach the count, and because the comparison is strict a bill sitting exactly on five hundred does not qualify. A table with no qualifying bills at all still produces one row reporting zero, since an aggregate without grouping always returns a single row.

SELECT COUNT(DISTINCT customer_id) AS rich_count
FROM Store
WHERE amount > 500;
