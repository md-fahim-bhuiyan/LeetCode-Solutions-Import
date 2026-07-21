from typing import List

class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:
        MOD = 10**9 + 7
        maxPos = min(arrLen - 1, steps)

        dp = [0] * (maxPos + 1)
        dp[0] = 1

        for _ in range(steps):
            new = [0] * (maxPos + 1)

            for pos in range(maxPos + 1):
                # Stay
                new[pos] = (new[pos] + dp[pos]) % MOD

                # Move left
                if pos > 0:
                    new[pos] = (new[pos] + dp[pos - 1]) % MOD

                # Move right
                if pos < maxPos:
                    new[pos] = (new[pos] + dp[pos + 1]) % MOD

            dp = new

        return dp[0]