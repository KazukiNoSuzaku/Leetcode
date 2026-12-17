-- Author: Kaustav Ghosh
-- Problem: Order Two Columns Independently
-- Approach: The two columns must be sorted separately and then set side by side, so sorting the table as whole rows would be wrong: that keeps each pair together, which is exactly the coupling to be broken. Instead each column is ranked on its own, the first ascending and the second descending, and the two rankings are joined position against position so that the smallest of one column meets the largest of the other. Numbering the rows rather than ranking them is what makes duplicates behave: equal values receive distinct consecutive numbers, so a column with repeats still contributes exactly as many positions as the table has rows and the join lines up one to one.

WITH ascending AS (
    SELECT
        first_col,
        ROW_NUMBER() OVER (ORDER BY first_col) AS position
    FROM Data
),
descending AS (
    SELECT
        second_col,
        ROW_NUMBER() OVER (ORDER BY second_col DESC) AS position
    FROM Data
)
SELECT a.first_col, d.second_col
FROM ascending AS a
JOIN descending AS d ON d.position = a.position
ORDER BY a.position;
