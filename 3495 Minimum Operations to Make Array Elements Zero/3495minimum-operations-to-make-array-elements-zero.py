from typing import List

class Solution:
    def minOperations(self, queries: List[List[int]]) -> int:
        # prefix sum of steps up to n
        def prefix(n: int) -> int:
            if n <= 0:
                return 0
            total, step, start = 0, 1, 1
            while start <= n:
                end = min(n, 4**step - 1)
                total += (end - start + 1) * step
                start = 4**step
                step += 1
            return total
        
        ans = 0
        for l, r in queries:
            totalSteps = prefix(r) - prefix(l - 1)
            ans += (totalSteps + 1) // 2   # ceil division
        return ans
