-- Author: Kaustav Ghosh
-- Problem: The Number of Users That Are Eligible for Discount
-- Approach: Eligibility is a property of a single purchase rather than of a user's total, so summing a user's amounts would wrongly let several small orders stand in for one large one; the filter therefore applies to individual rows, keeping those whose amount reaches the threshold and whose timestamp falls inside the interval. Both bounds are dates treated as the start of their day, so comparing a datetime against them directly gives the inclusive interval the statement asks for. A user with several qualifying purchases must still be counted once, which a distinct count of the user column handles, and the whole thing is wrapped in the stored function the problem requires so the three limits arrive as parameters.

CREATE FUNCTION getUserIDs(startDate DATE, endDate DATE, minAmount INT) RETURNS INT
BEGIN
    RETURN (
        SELECT COUNT(DISTINCT user_id) AS user_cnt
        FROM Purchases
        WHERE amount >= minAmount
          AND time_stamp BETWEEN startDate AND endDate
    );
END
