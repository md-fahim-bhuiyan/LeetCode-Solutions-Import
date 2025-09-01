class Solution:
    def minCost(self, houses, cost, m, n, target):
        kMax = 10**6 + 1
        mem = [[[0] * (n + 1) for _ in range(m)] for _ in range(target + 1)]

        def dfs(k, i, prevColor):
            if i == m or k < 0:
                return 0 if k == 0 else kMax
            if mem[k][i][prevColor] > 0:
                return mem[k][i][prevColor]
            if houses[i] > 0:
                mem[k][i][prevColor] = dfs(k - (prevColor != houses[i]), i + 1, houses[i])
                return mem[k][i][prevColor]

            res = kMax
            for color in range(1, n + 1):
                res = min(res, cost[i][color - 1] + dfs(k - (prevColor != color), i + 1, color))
            mem[k][i][prevColor] = res
            return res

        c = dfs(target, 0, 0)
        return -1 if c == kMax else c
