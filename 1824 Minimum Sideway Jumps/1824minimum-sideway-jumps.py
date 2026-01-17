class Solution:
    def minSideJumps(self, obstacles: list[int]) -> int:
        dp = [1, 0, 1]
        
        for obs in obstacles:
            if obs > 0:
                dp[obs - 1] = float('inf')
            
            min_val = min(dp)
            
            for i in range(3):
                if i + 1 != obs:
                    dp[i] = min(dp[i], min_val + 1)
                    
        return min(dp)