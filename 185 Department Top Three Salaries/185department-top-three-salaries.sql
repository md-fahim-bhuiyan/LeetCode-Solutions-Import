WITH DeptSalaryRanks AS (
    SELECT
        departmentId,
        salary,
        DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) AS salary_rank
    FROM Employee
),
TopSalaries AS (
    SELECT DISTINCT departmentId, salary
    FROM DeptSalaryRanks
    WHERE salary_rank <= 3
)
SELECT
    d.name AS Department,
    e.name AS Employee,
    e.salary AS Salary
FROM Employee e
JOIN Department d ON e.departmentId = d.id
JOIN TopSalaries ts ON e.departmentId = ts.departmentId AND e.salary = ts.salary
ORDER BY Department, Salary DESC;
