# Write your MySQL query statement below
WITH FirstPositive AS (
    SELECT 
        patient_id, 
        MIN(test_date) AS first_pos_date
    FROM covid_tests
    WHERE result = 'Positive'
    GROUP BY patient_id
),
FirstNegativeAfter AS (
    SELECT 
        fp.patient_id,
        fp.first_pos_date,
        MIN(ct.test_date) AS first_neg_date
    FROM FirstPositive fp
    JOIN covid_tests ct ON fp.patient_id = ct.patient_id
    WHERE ct.result = 'Negative' 
      AND ct.test_date > fp.first_pos_date
    GROUP BY fp.patient_id, fp.first_pos_date
)
SELECT 
    p.patient_id,
    p.patient_name,
    p.age,
    DATEDIFF(fna.first_neg_date, fna.first_pos_date) AS recovery_time
FROM patients p
JOIN FirstNegativeAfter fna ON p.patient_id = fna.patient_id
ORDER BY recovery_time ASC, p.patient_name ASC;