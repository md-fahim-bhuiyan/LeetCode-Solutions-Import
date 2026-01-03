class Solution:
    def palindromePartition(self, s: str, K: int) -> int:
        n = len(s)

        dp = [[n] * (K + 1) for _ in range(n + 1)]
        cost = [[0] * n for _ in range(n)]

        for d in range(1, n):
            i, j = 0, d
            while j < n:
                cost[i][j] = (0 if s[i] == s[j] else 1) + (cost[i + 1][j - 1] if i + 1 <= j - 1 else 0)
                i += 1
                j += 1

        for i in range(1, n + 1):
            dp[i][1] = cost[0][i - 1]

        for k in range(2, K + 1):
            for i in range(k, n + 1):
                for j in range(k - 1, i):
                    dp[i][k] = min(dp[i][k], dp[j][k - 1] + cost[j][i - 1])

        return dp[n][K]
