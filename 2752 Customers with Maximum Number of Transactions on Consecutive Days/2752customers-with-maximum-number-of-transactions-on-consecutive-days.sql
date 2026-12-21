WITH Streaks AS (
    SELECT 
        customer_id,
        DATE_SUB(transaction_date, INTERVAL ROW_NUMBER() OVER (
            PARTITION BY customer_id 
            ORDER BY transaction_date
        ) DAY) AS streak_group
    FROM Transactions
),
StreakCounts AS (
    SELECT 
        customer_id,
        COUNT(*) AS consecutive_days
    FROM Streaks
    GROUP BY customer_id, streak_group
),
RankedCustomers AS (
    SELECT 
        customer_id,
        RANK() OVER (ORDER BY consecutive_days DESC) AS rnk
    FROM StreakCounts
)
SELECT DISTINCT customer_id
FROM RankedCustomers
WHERE rnk = 1
ORDER BY customer_id ASC;
