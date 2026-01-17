class Solution:
    def maximumScore(self, a: int, b: int, c: int) -> int:
        total_sum = a + b + c
        max_val = max(a, b, c)
        
        x = total_sum // 2
        y = total_sum - max_val
        
        return min(x, y)