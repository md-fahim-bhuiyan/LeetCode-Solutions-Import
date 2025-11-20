class Solution:
    def minCost(self, m: int, n: int, wait: List[List[int]]) -> int:
        dp = [[inf] * n for _ in range(m)]
        dp[0][0] = 0
        for i in range(m):
            for j in range(n):
                if i == j == 0:
                    continue
                if i-1 >= 0:
                    dp[i][j] = min(dp[i][j], dp[i-1][j] + (i+1)*(j+1) + wait[i][j])
                if j-1 >= 0:
                    dp[i][j] = min(dp[i][j], dp[i][j-1] + (i+1)*(j+1) + wait[i][j])
        return dp[m-1][n-1] + 1 - wait[m-1][n-1]