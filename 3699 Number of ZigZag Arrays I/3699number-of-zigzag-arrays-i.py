class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        m = r - l + 1
        dp_up = [0] * m
        dp_down = [0] * m
        for y in range(m):
            dp_up[y] = y
            dp_down[y] = m - 1 - y
        if n == 2:
            return (sum(dp_up) + sum(dp_down)) % MOD
        for _ in range(3, n + 1):
            prefix_down = [0] * (m + 1)
            for i in range(m):
                prefix_down[i + 1] = (prefix_down[i] + dp_down[i]) % MOD
            suffix_up = [0] * (m + 1)
            for i in range(m - 1, -1, -1):
                suffix_up[i] = (suffix_up[i + 1] + dp_up[i]) % MOD
            new_up = [0] * m
            new_down = [0] * m
            for i in range(m):
                new_up[i] = prefix_down[i]
                new_down[i] = suffix_up[i + 1]
            dp_up, dp_down = new_up, new_down
        return (sum(dp_up) + sum(dp_down)) % MOD