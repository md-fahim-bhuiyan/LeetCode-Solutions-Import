WITH filt AS (
  SELECT *, ROW_NUMBER() OVER (ORDER BY id) rn
  FROM Stadium
  WHERE people >= 100
), grp AS (
  SELECT *, id - rn AS g
  FROM filt
), keep AS (
  SELECT g
  FROM grp
  GROUP BY g
  HAVING COUNT(*) >= 3
)
SELECT id, visit_date, people
FROM grp
WHERE g IN (SELECT g FROM keep)
ORDER BY visit_date;
