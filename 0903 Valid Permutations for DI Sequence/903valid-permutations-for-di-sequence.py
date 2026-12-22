class Solution:
    def numPermsDISequence(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        dp = [[0] * (n + 1) for _ in range(n + 1)]

        for j in range(n + 1):
            dp[0][j] = 1

        for i in range(1, n + 1):
            if s[i - 1] == 'I':
                postfix = 0
                for j in range(n - i, -1, -1):
                    postfix = (postfix + dp[i - 1][j + 1]) % MOD
                    dp[i][j] = postfix
            else:
                prefix = 0
                for j in range(n - i + 1):
                    prefix = (prefix + dp[i - 1][j]) % MOD
                    dp[i][j] = prefix

        return dp[n][0]
