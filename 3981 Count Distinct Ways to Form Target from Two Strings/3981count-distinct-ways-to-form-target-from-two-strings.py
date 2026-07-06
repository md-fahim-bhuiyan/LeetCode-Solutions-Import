class Solution:
    def interleaveCharacters(self, word1: str, word2: str, target: str) -> int:
        MOD = 10**9 + 7
        n, m = len(word1), len(word2)

        dp = [[[0] * 4 for _ in range(m + 1)] for _ in range(n + 1)]
        dp[0][0][0] = 1

        for ch in target:
            new = [[[0] * 4 for _ in range(m + 1)] for _ in range(n + 1)]

            for j in range(m + 1):
                sums = [0] * 4

                for i in range(n + 1):
                    for mask in range(4):
                        sums[mask] = (sums[mask] + dp[i][j][mask]) % MOD

                    if i < n and word1[i] == ch:
                        for mask in range(4):
                            new[i + 1][j][mask | 1] = (
                                new[i + 1][j][mask | 1] + sums[mask]
                            ) % MOD

            for i in range(n + 1):
                sums = [0] * 4

                for j in range(m + 1):
                    for mask in range(4):
                        sums[mask] = (sums[mask] + dp[i][j][mask]) % MOD

                    if j < m and word2[j] == ch:
                        for mask in range(4):
                            new[i][j + 1][mask | 2] = (
                                new[i][j + 1][mask | 2] + sums[mask]
                            ) % MOD

            dp = new

        answer = 0

        for i in range(n + 1):
            for j in range(m + 1):
                answer = (answer + dp[i][j][3]) % MOD

        return answer