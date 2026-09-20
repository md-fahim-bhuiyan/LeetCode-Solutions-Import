class Solution:
    def minDays(self, n: int) -> int:
        inf = 10**18
        dp = [inf] * (n + 1)
        dp[0] = -1

        k = 1
        triangular = []

        while k * (k + 1) // 2 <= n:
            triangular.append((k * (k + 1) // 2, k))
            k += 1

        for score in range(1, n + 1):
            for points, days in triangular:
                if points > score:
                    break

                dp[score] = min(
                    dp[score],
                    dp[score - points] + days + 1
                )

        return dp[n]