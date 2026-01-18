# Write your MySQL query statement below
WITH RankedReviews AS (
    SELECT 
        employee_id,
        rating,
        ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY review_date DESC) as recency_rank,
        LAG(rating, 1) OVER (PARTITION BY employee_id ORDER BY review_date ASC) as prev_rating,
        LAG(rating, 2) OVER (PARTITION BY employee_id ORDER BY review_date ASC) as second_prev_rating
    FROM performance_reviews
),
LastThreeOnly AS (
    SELECT 
        employee_id,
        rating AS latest_rating,
        prev_rating AS middle_rating,
        second_prev_rating AS earliest_rating
    FROM RankedReviews
    WHERE recency_rank = 1 
      AND prev_rating IS NOT NULL 
      AND second_prev_rating IS NOT NULL
)
SELECT 
    e.employee_id,
    e.name,
    (lt.latest_rating - lt.earliest_rating) AS improvement_score
FROM employees e
JOIN LastThreeOnly lt ON e.employee_id = lt.employee_id
WHERE lt.latest_rating > lt.middle_rating 
  AND lt.middle_rating > lt.earliest_rating
ORDER BY improvement_score DESC, e.name ASC;