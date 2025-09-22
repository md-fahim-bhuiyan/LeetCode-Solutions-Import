# Write your MySQL query statement below
WITH customer_stats AS (
    SELECT
        customer_id,
        SUM(CASE WHEN transaction_type = 'purchase' THEN 1 ELSE 0 END) AS purchase_count,
        SUM(CASE WHEN transaction_type = 'refund' THEN 1 ELSE 0 END) AS refund_count,
        DATEDIFF(MAX(transaction_date), MIN(transaction_date)) AS active_days
    FROM customer_transactions
    GROUP BY customer_id
)
SELECT customer_id
FROM customer_stats
WHERE purchase_count >= 3
  AND active_days >= 30
  AND (refund_count * 1.0) / (purchase_count + refund_count) < 0.20
ORDER BY customer_id;
