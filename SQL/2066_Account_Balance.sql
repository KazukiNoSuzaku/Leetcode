-- Author: Kaustav Ghosh
-- Problem: Account Balance
-- Approach: Each transaction's balance is the running total of every transaction that account has made up to and including that day, which is a prefix sum taken separately per account. Turning the transaction type into a sign first means deposits and withdrawals can be added by the same running total rather than handled as two cases, so a single window partitioned by account and ordered by day produces every balance in one pass over the table. The window frame is stated in rows rather than left to the default, which keeps each row's total strictly cumulative; the account and day pair is unique so no two rows of one account could be lumped together anyway, but saying so makes the intent explicit rather than reliant on that fact.

SELECT
    account_id,
    day,
    SUM(CASE WHEN type = 'Deposit' THEN amount ELSE -amount END) OVER (
        PARTITION BY account_id
        ORDER BY day
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS balance
FROM Transactions
ORDER BY account_id, day;
