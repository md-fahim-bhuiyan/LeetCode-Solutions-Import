class Solution:
    def average(self, salary):
        total = sum(salary)
        min_salary = min(salary)
        max_salary = max(salary)
        n = len(salary)
        
        return (total - min_salary - max_salary) / (n - 2)
