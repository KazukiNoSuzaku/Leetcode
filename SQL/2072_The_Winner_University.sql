-- Author: Kaustav Ghosh
-- Problem: The Winner University
-- Approach: Each university's standing comes down to a single number, how many of its students scored at least ninety, so the two tables are reduced to one count apiece by independent subqueries and then compared. Because each subquery aggregates without grouping it always yields exactly one row, even when a table holds no qualifying students or no students at all, so joining the two always produces exactly one row to report and the empty cases need no special handling. A case expression then maps the comparison onto the three stated outcomes, with equality falling through to the draw.

SELECT CASE
           WHEN new_york.excellent > california.excellent THEN 'New York University'
           WHEN new_york.excellent < california.excellent THEN 'California University'
           ELSE 'No Winner'
       END AS winner
FROM (SELECT COUNT(*) AS excellent FROM NewYork WHERE score >= 90) AS new_york,
     (SELECT COUNT(*) AS excellent FROM California WHERE score >= 90) AS california;
