# Write your MySQL query statement below
WITH TopPerformers AS (
    SELECT user_id
    FROM course_completions
    GROUP BY user_id
    HAVING COUNT(*) >= 5 AND AVG(course_rating) >= 4
),
CoursePairs AS (
    SELECT 
        course_name AS first_course,
        LEAD(course_name) OVER (PARTITION BY user_id ORDER BY completion_date) AS second_course
    FROM course_completions
    WHERE user_id IN (SELECT user_id FROM TopPerformers)
)
SELECT 
    first_course, 
    second_course, 
    COUNT(*) AS transition_count
FROM CoursePairs
WHERE second_course IS NOT NULL
GROUP BY 1, 2
ORDER BY 3 DESC, 1, 2;