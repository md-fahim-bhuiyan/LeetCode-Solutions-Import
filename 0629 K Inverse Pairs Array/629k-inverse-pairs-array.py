class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        if k == 0:
            return 1
        # prev[j] = number of perms of length i-1 with j inverse pairs
        prev = [0] * (k + 1)
        prev[0] = 1

        for i in range(1, n + 1):
            curr = [0] * (k + 1)
            running = 0
            # for each possible inverse-pair count j
            for j in range(0, k + 1):
                running = (running + prev[j]) % MOD
                if j - i >= 0:
                    running = (running - prev[j - i]) % MOD
                curr[j] = running
            prev = curr

        return prev[k] % MOD
