-- Author: Kaustav Ghosh
-- Problem: The Airport With the Most Traffic
-- Approach: An airport's traffic counts flights in both directions, so each row is read twice, once crediting the departure airport and once the arrival airport, after which a single grouping totals the flights per airport. The two readings are combined with UNION ALL rather than UNION, which matters: a pair of airports may appear in the table in both directions with the same count, and plain UNION would then see the mirrored rows as duplicates of the originals and silently discard them, halving those airports' totals. Since several airports may tie for the lead, the totals are computed once and every airport matching the largest of them is reported, rather than taking a single top row.

WITH both_directions AS (
    SELECT departure_airport AS airport_id, flights_count FROM Flights
    UNION ALL
    SELECT arrival_airport AS airport_id, flights_count FROM Flights
),
traffic AS (
    SELECT airport_id, SUM(flights_count) AS total
    FROM both_directions
    GROUP BY airport_id
)
SELECT airport_id
FROM traffic
WHERE total = (SELECT MAX(total) FROM traffic);
