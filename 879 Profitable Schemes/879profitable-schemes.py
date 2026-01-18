class Solution:
    def profitableSchemes(self, n: int, min_profit: int, group: list[int], profit: list[int]) -> int:
        MOD = 1_000_000_007
        dp = [[0] * (min_profit + 1) for _ in range(n + 1)]
        
        for i in range(n + 1):
            dp[i][0] = 1
            
        for g, p in zip(group, profit):
            for i in range(n, g - 1, -1):
                for j in range(min_profit, -1, -1):
                    dp[i][j] = (dp[i][j] + dp[i - g][max(0, j - p)]) % MOD
                    
        return dp[n][min_profit]