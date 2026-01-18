WITH RankedSessions AS (
    SELECT 
        student_id,
        subject,
        session_date,
        hours_studied,
        -- Check gap with the previous session
        LAG(session_date) OVER(PARTITION BY student_id ORDER BY session_date) as prev_date,
        -- Get subject from sessions ago (potential cycle lengths 3, 4, 5)
        LAG(subject, 3) OVER(PARTITION BY student_id ORDER BY session_date) as lag3,
        LAG(subject, 4) OVER(PARTITION BY student_id ORDER BY session_date) as lag4,
        LAG(subject, 5) OVER(PARTITION BY student_id ORDER BY session_date) as lag5,
        -- Track position to ensure we have enough sessions for the cycle
        ROW_NUMBER() OVER(PARTITION BY student_id ORDER BY session_date) as rn
    FROM study_sessions
),
GapCheck AS (
    SELECT 
        *,
        -- Flag any session that breaks the "max 2-day gap" rule
        CASE WHEN DATEDIFF(session_date, prev_date) > 2 THEN 1 ELSE 0 END as is_invalid_gap
    FROM RankedSessions
),
PotentialCycles AS (
    SELECT 
        student_id,
        -- Check each possible k (5, 4, 3) in descending order to find the max cycle length
        CASE 
            WHEN COUNT(*) >= 10 AND SUM(CASE WHEN rn > 5 THEN (subject = lag5) ELSE 1 END) = COUNT(*) THEN 5
            WHEN COUNT(*) >= 8 AND SUM(CASE WHEN rn > 4 THEN (subject = lag4) ELSE 1 END) = COUNT(*) THEN 4
            WHEN COUNT(*) >= 6 AND SUM(CASE WHEN rn > 3 THEN (subject = lag3) ELSE 1 END) = COUNT(*) THEN 3
            ELSE 0 
        END as cycle_length,
        SUM(hours_studied) as total_study_hours,
        MAX(is_invalid_gap) as has_gap_error
    FROM GapCheck
    GROUP BY student_id
)
SELECT 
    p.student_id,
    s.student_name,
    s.major,
    p.cycle_length,
    p.total_study_hours
FROM PotentialCycles p
JOIN students s ON p.student_id = s.student_id
WHERE p.cycle_length >= 3 
  AND p.has_gap_error = 0
ORDER BY p.cycle_length DESC, p.total_study_hours DESC;