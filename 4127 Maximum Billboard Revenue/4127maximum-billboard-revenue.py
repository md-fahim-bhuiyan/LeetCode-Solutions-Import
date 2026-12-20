from bisect import bisect_left, bisect_right

class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        a = positions
        b = revenue
        f = [0] * (n + 1)
        g = [0] * (n + 1)

        for i in range(1, n + 1):
            m = bisect_right(a, a[i - 1] - gap)
            f[i] = max(f[i - 1], b[i - 1] + f[m])

        for i in range(n - 1, -1, -1):
            k = bisect_left(a, a[i] + gap)
            g[i] = max(g[i + 1], b[i] + g[k])

        z = f[n]
        c = 2 * gap

        for i in range(n):
            x = bisect_right(a, a[i] - c)
            y = bisect_left(a, a[i] + c)
            z = max(z, boost * b[i] + f[x] + g[y])

        return z