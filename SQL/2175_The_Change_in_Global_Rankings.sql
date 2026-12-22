-- Author: Kaustav Ghosh
-- Problem: The Change in Global Rankings
-- Approach: Both rankings are produced by the same rule, points descending with the name breaking ties, so the before and after positions are two ranking windows over the same joined rows, one ordered by the stored points and the other by those points plus the change. Subtracting the second from the first gives the movement, with a negative result meaning the team climbed. The subtraction is done on values cast to a signed type on purpose: ranking functions yield an unsigned integer, so subtracting a larger rank from a smaller one would wrap around to an enormous positive number instead of going negative, which would silently invert the answer for every team that improved.

SELECT
    t.team_id,
    t.name,
    CAST(RANK() OVER (ORDER BY t.points DESC, t.name) AS SIGNED)
      - CAST(RANK() OVER (ORDER BY (t.points + c.points_change) DESC, t.name) AS SIGNED)
      AS rank_diff
FROM TeamPoints AS t
JOIN PointsChange AS c ON c.team_id = t.team_id;
