WITH FirstLogin AS (
    SELECT 
        player_id, 
        MIN(event_date) AS first_login
    FROM Activity
    GROUP BY player_id
),
NextDayLogin AS (
    SELECT DISTINCT fl.player_id
    FROM FirstLogin fl
    JOIN Activity a ON a.player_id = fl.player_id 
        AND a.event_date = DATE_ADD(fl.first_login, INTERVAL 1 DAY)
)
SELECT
    ROUND(COUNT(ndl.player_id) * 1.0 / (SELECT COUNT(DISTINCT player_id) FROM Activity), 2) AS fraction
FROM NextDayLogin ndl;
