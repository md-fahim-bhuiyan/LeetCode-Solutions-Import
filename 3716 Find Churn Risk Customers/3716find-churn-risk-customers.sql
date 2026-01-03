WITH user_stats AS (
    SELECT
        user_id,
        MAX(monthly_amount) AS max_historical_amount,
        MIN(event_date) AS first_date,
        MAX(event_date) AS last_date,
        SUM(CASE WHEN event_type = 'downgrade' THEN 1 ELSE 0 END) AS downgrade_count,
        SUM(CASE WHEN event_type = 'cancel' THEN 1 ELSE 0 END) AS cancel_count
    FROM subscription_events
    GROUP BY user_id
),
current_plan AS (
    SELECT 
        se.user_id,
        se.plan_name AS current_plan,
        se.monthly_amount AS current_monthly_amount,
        se.event_type AS last_event_type,
        se.event_date AS last_event_date
    FROM subscription_events se
    JOIN (
        SELECT user_id, MAX(event_date) AS last_event_date
        FROM subscription_events
        GROUP BY user_id
    ) le 
    ON se.user_id = le.user_id AND se.event_date = le.last_event_date
)
SELECT 
    c.user_id,
    c.current_plan,
    c.current_monthly_amount,
    u.max_historical_amount,
    DATEDIFF(c.last_event_date, u.first_date) AS days_as_subscriber
FROM current_plan c
JOIN user_stats u ON c.user_id = u.user_id
WHERE c.last_event_type <> 'cancel'                 -- last event not cancel
  AND u.cancel_count = 0                             -- user has never canceled
  AND u.downgrade_count >= 1                         -- at least one downgrade
  AND c.current_monthly_amount < 0.5 * u.max_historical_amount -- current <50% of max
  AND DATEDIFF(c.last_event_date, u.first_date) >= 60          -- subscriber ≥ 60 days
ORDER BY days_as_subscriber DESC, c.user_id ASC;
