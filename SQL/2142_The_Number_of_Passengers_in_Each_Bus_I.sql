-- Author: Kaustav Ghosh
-- Problem: The Number of Passengers in Each Bus I
-- Approach: A bus takes every passenger who has arrived by its own time and not yet boarded, so the passengers it collects are exactly those who had arrived by its time minus those who had arrived by the previous bus's time. Counting the first part is an outer join of each bus to the passengers who arrived no later, which also leaves a bus with nobody waiting counted as zero rather than dropped. Subtracting the previous bus's running total then isolates the new arrivals, and that previous bus must be found by arrival time rather than by identifier, since nothing in the schema makes the identifiers follow the arrival order; the final ordering by identifier is a separate matter and is applied last.

WITH waiting_by_bus AS (
    SELECT
        b.bus_id,
        b.arrival_time,
        COUNT(p.passenger_id) AS waiting
    FROM Buses AS b
    LEFT JOIN Passengers AS p ON p.arrival_time <= b.arrival_time
    GROUP BY b.bus_id, b.arrival_time
)
SELECT
    bus_id,
    waiting - LAG(waiting, 1, 0) OVER (ORDER BY arrival_time) AS passengers_cnt
FROM waiting_by_bus
ORDER BY bus_id;
