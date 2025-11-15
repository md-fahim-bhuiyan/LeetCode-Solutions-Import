class Solution:
    MAX = 1_000_000_000

    def mergeStones(self, stones, K):
        n = len(stones)
        mem = [[[self.MAX for _ in range(K + 1)] for _ in range(n)] for _ in range(n)]
        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + stones[i]

        cost = self._merge(stones, 0, n - 1, 1, K, prefix, mem)
        return -1 if cost == self.MAX else cost

    # Returns min cost to merge stones[i..j] into k piles
    def _merge(self, stones, i, j, k, K, prefix, mem):
        if (j - i + 1 - k) % (K - 1) != 0:
            return self.MAX

        if i == j:
            return 0 if k == 1 else self.MAX

        if mem[i][j][k] != self.MAX:
            return mem[i][j][k]

        if k == 1:
            mem[i][j][k] = self._merge(stones, i, j, K, K, prefix, mem) + (prefix[j + 1] - prefix[i])
            return mem[i][j][k]

        for m in range(i, j, K - 1):
            mem[i][j][k] = min(
                mem[i][j][k],
                self._merge(stones, i, m, 1, K, prefix, mem)
                + self._merge(stones, m + 1, j, k - 1, K, prefix, mem)
            )

        return mem[i][j][k]
