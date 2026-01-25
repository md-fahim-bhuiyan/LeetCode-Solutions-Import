class Solution:
    def maxTrailingZeros(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        L2, L5 = [[0]*n for _ in range(m)], [[0]*n for _ in range(m)]
        T2, T5 = [[0]*n for _ in range(m)], [[0]*n for _ in range(m)]

        def cnt(v):
            c2 = c5 = 0
            while v and v % 2 == 0: v //= 2; c2 += 1
            while v and v % 5 == 0: v //= 5; c5 += 1
            return c2, c5

        for i in range(m):
            for j in range(n):
                c2, c5 = cnt(grid[i][j])
                L2[i][j] = c2 + (L2[i][j-1] if j else 0)
                L5[i][j] = c5 + (L5[i][j-1] if j else 0)
                T2[i][j] = c2 + (T2[i-1][j] if i else 0)
                T5[i][j] = c5 + (T5[i-1][j] if i else 0)

        ans = 0
        for i in range(m):
            for j in range(n):
                c2, c5 = cnt(grid[i][j])
                l2, l5, t2, t5 = L2[i][j], L5[i][j], T2[i][j], T5[i][j]
                r2, r5 = L2[i][-1] - l2 + c2, L5[i][-1] - l5 + c5
                d2, d5 = T2[-1][j] - t2 + c2, T5[-1][j] - t5 + c5
                ans = max(ans, min(l2+t2-c2, l5+t5-c5), min(r2+t2-c2, r5+t5-c5),
                               min(l2+d2-c2, l5+d5-c5), min(r2+d2-c2, r5+d5-c5))
        return ans