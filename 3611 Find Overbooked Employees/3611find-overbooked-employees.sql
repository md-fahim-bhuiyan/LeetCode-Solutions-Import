WITH WeeklyMeetingHours AS (
    SELECT 
        employee_id,
        DATE_SUB(meeting_date, INTERVAL (WEEKDAY(meeting_date)) DAY) AS week_start_date,
        SUM(duration_hours) AS total_weekly_hours
    FROM meetings
    GROUP BY employee_id, week_start_date
),
HeavyWeekCounts AS (
    SELECT 
        employee_id,
        COUNT(*) AS meeting_heavy_weeks
    FROM WeeklyMeetingHours
    WHERE total_weekly_hours > 20
    GROUP BY employee_id
)
SELECT 
    e.employee_id,
    e.employee_name,
    e.department,
    h.meeting_heavy_weeks
FROM employees e
JOIN HeavyWeekCounts h ON e.employee_id = h.employee_id
WHERE h.meeting_heavy_weeks >= 2
ORDER BY 
    h.meeting_heavy_weeks DESC, 
    e.employee_name ASC;