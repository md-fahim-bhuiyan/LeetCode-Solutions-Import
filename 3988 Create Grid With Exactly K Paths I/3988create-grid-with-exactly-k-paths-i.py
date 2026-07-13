import math

class Solution:
    def createGrid(self, m: int, n: int, k: int) -> list[str]:
        
        if math.comb(m + n - 2, m - 1) < k:
            return []
            
        grid = [['.'] * n for _ in range(m)]
        
        def count_paths() -> int:
            """Dynamic Programming to count valid paths from (0,0) to (m-1,n-1)."""
            if grid[0][0] == '#' or grid[-1][-1] == '#':
                return 0
                
            dp = [0] * n
            dp[0] = 1
            
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == '#':
                        dp[j] = 0
                    elif j > 0:
                        dp[j] += dp[j - 1]
            return dp[-1]
            
        def backtrack(r: int, c: int) -> bool:
            paths = count_paths()
            
            if paths == k:
                return True
            if paths < k or r == m:
                return False
                
            next_r, next_c = (r, c + 1) if c + 1 < n else (r + 1, 0)
            
            if not ((r == 0 and c == 0) or (r == m - 1 and c == n - 1)):
                grid[r][c] = '#'
                if count_paths() >= k:
                    if backtrack(next_r, next_c):
                        return True
                grid[r][c] = '.'
                
            if backtrack(next_r, next_c):
                return True
                
            return False
            
        if backtrack(0, 0):
            return ["".join(row) for row in grid]
            
        return []   