-- Author: Kaustav Ghosh
-- Problem: The Category of Each Member in the Store
-- Approach: Every member must appear in the output even with no visits at all, so the members are the left side of two outer joins, first to their visits and then from those visits to their purchases, and the result is grouped back to one row per member. Counting a specific column rather than rows is what makes the outer joins behave: a member with no visits counts zero visits, and a visit with no purchase contributes nothing to the purchase count. The tiers are then decided by a case expression, with the no-visits case tested first so the ratio is never formed when there is nothing to divide by. The thresholds are written as cross-multiplications rather than as a division, which keeps the comparison in exact integers so a rate landing precisely on a boundary is classified by the stated rule instead of by rounding.

SELECT
    m.member_id,
    m.name,
    CASE
        WHEN COUNT(v.visit_id) = 0 THEN 'Bronze'
        WHEN 100 * COUNT(p.visit_id) >= 80 * COUNT(v.visit_id) THEN 'Diamond'
        WHEN 100 * COUNT(p.visit_id) >= 50 * COUNT(v.visit_id) THEN 'Gold'
        ELSE 'Silver'
    END AS category
FROM Members AS m
LEFT JOIN Visits AS v ON v.member_id = m.member_id
LEFT JOIN Purchases AS p ON p.visit_id = v.visit_id
GROUP BY m.member_id, m.name;
