-- Author: Kaustav Ghosh
-- Problem: Longest Winning Streak
-- Approach: Consecutive matches sharing one result form a run, and such runs are picked out by the classic difference of two row numberings: within a player, numbering all matches by day and numbering the matches of each result separately by day, the gap between those two numbers stays constant across a run and changes whenever the result changes. Grouping by that gap therefore collects each run, and counting only the won matches inside a group gives that run's length while a run of draws or losses contributes nothing. Taking the largest such count per player gives the longest winning streak, and a player who never won still forms groups whose counts are all zero, which is exactly the answer required for them, so nobody drops out of the result.

WITH numbered AS (
    SELECT
        player_id,
        result,
        ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY match_day)
          - ROW_NUMBER() OVER (PARTITION BY player_id, result ORDER BY match_day) AS run_id
    FROM Matches
),
runs AS (
    SELECT
        player_id,
        SUM(CASE WHEN result = 'Win' THEN 1 ELSE 0 END) AS wins
    FROM numbered
    GROUP BY player_id, run_id
)
SELECT player_id, MAX(wins) AS longest_streak
FROM runs
GROUP BY player_id;
