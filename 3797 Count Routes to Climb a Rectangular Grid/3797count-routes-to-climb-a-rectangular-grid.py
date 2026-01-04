class Solution:
    def numberOfRoutes(self, grid: List[str], d: int) -> int:
        MOD = 10**9 + 7
        n = len(grid)
        m = len(grid[0])
        
        
        dp = [0] * m
        
       
        for c in range(m):
            if grid[n-1][c] == '.':
                dp[c] = 1
                
        
        for r in range(n - 1, -1, -1):
           
            prefix_dp = [0] * (m + 1)
            for i in range(m):
                prefix_dp[i+1] = (prefix_dp[i] + dp[i]) % MOD
            
            
            H = [0] * m
            for c in range(m):
                if grid[r][c] == '.':

                    left = max(0, c - d)
                    right = min(m - 1, c + d)
                    

                    range_sum = (prefix_dp[right+1] - prefix_dp[left]) % MOD
                    
           
                    val = (range_sum - dp[c]) % MOD
                    H[c] = val
            

            if r == 0:
                ans = 0
                for c in range(m):
                    ans = (ans + dp[c] + H[c]) % MOD
                return ans
            
        
     
            T = [(dp[c] + H[c]) % MOD for c in range(m)]
            
      
            prefix_T = [0] * (m + 1)
            for i in range(m):
                prefix_T[i+1] = (prefix_T[i] + T[i]) % MOD
            
            next_dp = [0] * m
            
            
            dist_sq = d*d - 1
            
            if dist_sq >= 0:
                ver_range = math.isqrt(dist_sq)
                
                for c in range(m):
                    if grid[r-1][c] == '.':
                        left = max(0, c - ver_range)
                        right = min(m - 1, c + ver_range)
                        
                      
                        ways = (prefix_T[right+1] - prefix_T[left]) % MOD
                        next_dp[c] = ways
        
            dp = next_dp
            
        return 0