# Write your MySQL query statement below
WITH TripEfficiencies AS (
    SELECT 
        driver_id,
        CASE 
            WHEN MONTH(trip_date) BETWEEN 1 AND 6 THEN 'H1'
            WHEN MONTH(trip_date) BETWEEN 7 AND 12 THEN 'H2'
        END AS half_year,
        (distance_km / fuel_consumed) AS efficiency
    FROM trips
),
HalfAverages AS (
    SELECT 
        driver_id,
        AVG(CASE WHEN half_year = 'H1' THEN efficiency END) AS first_half_avg,
        AVG(CASE WHEN half_year = 'H2' THEN efficiency END) AS second_half_avg
    FROM TripEfficiencies
    GROUP BY driver_id
    HAVING first_half_avg IS NOT NULL AND second_half_avg IS NOT NULL
)
SELECT 
    h.driver_id,
    d.driver_name,
    ROUND(h.first_half_avg, 2) AS first_half_avg,
    ROUND(h.second_half_avg, 2) AS second_half_avg,
    ROUND(h.second_half_avg - h.first_half_avg, 2) AS efficiency_improvement
FROM HalfAverages h
JOIN drivers d ON h.driver_id = d.driver_id
WHERE h.second_half_avg > h.first_half_avg
ORDER BY efficiency_improvement DESC, driver_name ASC;