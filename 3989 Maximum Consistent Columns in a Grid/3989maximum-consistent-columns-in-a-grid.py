from typing import List

class Solution:
    def maxConsistentColumns(self, grid: List[List[int]], limit: int) -> int:
        
        m = len(grid)
        n = len(grid[0])
        
        dp = [1] * n
        
        for v in range(n):
            for u in range(v):
                is_valid = True
                for i in range(m):
                    if abs(grid[i][v] - grid[i][u]) > limit:
                        is_valid = False
                        break
                
                if is_valid:
                    if dp[u] + 1 > dp[v]:
                        dp[v] = dp[u] + 1
                        
        return max(dp)