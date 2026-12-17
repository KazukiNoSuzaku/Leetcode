-- Author: Kaustav Ghosh
-- Problem: The Number of Passengers in Each Bus II
-- Approach: Capacities make the boarding genuinely sequential, since how many passengers one bus leaves behind decides what the next bus finds waiting, so the answer is a recurrence rather than a single aggregate. Numbering the buses by arrival time and attaching to each the count of passengers who had arrived by then reduces that recurrence to one carried quantity: the running total of everyone who has boarded so far. A bus then finds waiting the passengers arrived by its time minus that running total, and takes the smaller of its capacity and that figure. A recursive query walks the buses in arrival order carrying the running total forward, which keeps the whole thing in standard SQL rather than relying on session variables, and the required ordering by identifier is applied at the end since the identifiers need not follow the arrival order.

WITH RECURSIVE ordered AS (
    SELECT
        b.bus_id,
        b.capacity,
        ROW_NUMBER() OVER (ORDER BY b.arrival_time) AS seq,
        (
            SELECT COUNT(*)
            FROM Passengers AS p
            WHERE p.arrival_time <= b.arrival_time
        ) AS arrived
    FROM Buses AS b
),
boarding AS (
    SELECT
        o.bus_id,
        o.seq,
        CASE WHEN o.capacity < o.arrived THEN o.capacity ELSE o.arrived END AS took,
        CASE WHEN o.capacity < o.arrived THEN o.capacity ELSE o.arrived END AS boarded
    FROM ordered AS o
    WHERE o.seq = 1
    UNION ALL
    SELECT
        o.bus_id,
        o.seq,
        CASE WHEN o.capacity < o.arrived - prior.boarded
             THEN o.capacity ELSE o.arrived - prior.boarded END,
        prior.boarded + CASE WHEN o.capacity < o.arrived - prior.boarded
                             THEN o.capacity ELSE o.arrived - prior.boarded END
    FROM boarding AS prior
    JOIN ordered AS o ON o.seq = prior.seq + 1
)
SELECT bus_id, took AS passengers_cnt
FROM boarding
ORDER BY bus_id;
