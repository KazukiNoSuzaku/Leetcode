-- Author: Kaustav Ghosh
-- Problem: Build the Equation
-- Approach: Each term is rendered on its own and the terms are then joined, so the only real work is a case expression over the power: a power of zero drops the variable entirely, a power of one keeps the variable but not the exponent, and anything higher carries both. The sign is always written, which for a positive factor means prepending a plus since the number's own text carries none, while a negative factor already supplies its minus. Joining with a group concatenation ordered by descending power puts the terms in the required order, and appending the right-hand side to the joined text completes the equation.

SELECT CONCAT(
           GROUP_CONCAT(term ORDER BY power DESC SEPARATOR ''),
           '=0'
       ) AS equation
FROM (
    SELECT
        power,
        CASE
            WHEN power = 0 THEN IF(factor > 0, CONCAT('+', factor), CAST(factor AS CHAR))
            WHEN power = 1 THEN CONCAT(IF(factor > 0, CONCAT('+', factor), CAST(factor AS CHAR)), 'X')
            ELSE CONCAT(IF(factor > 0, CONCAT('+', factor), CAST(factor AS CHAR)), 'X^', power)
        END AS term
    FROM Terms
) AS rendered;
