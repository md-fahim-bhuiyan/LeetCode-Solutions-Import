class Solution:
    def minTime(self, n, k, m, t, f):
        if n > 1 and k == 1:
            return -1.0

        import sys, heapq, math
        from itertools import combinations

        full = (1 << n) - 1
        pq = [(0.0, 0, 0, 0)]
        vis = {}

        while pq:
            x, a, b, c = heapq.heappop(pq)
            if vis.get((a, b, c), sys.maxsize) <= x:
                continue
            vis[(a, b, c)] = x
            if a == full and c:
                return round(x, 5)
            if c == 0:
                rem = [i for i in range(n) if not (a >> i & 1)]
                for j in range(1, min(k, len(rem)) + 1):
                    for grp in combinations(rem, j):
                        d = max(t[i] for i in grp) * f[b]
                        nb = (b + math.floor(d)) % m
                        na = a
                        for i in grp:
                            na |= 1 << i
                        heapq.heappush(pq, (x + d, na, nb, 1))
            else:
                if a != full:
                    for i in range(n):
                        if a >> i & 1:
                            d = t[i] * f[b]
                            nb = (b + math.floor(d)) % m
                            na = a & ~(1 << i)
                            heapq.heappush(pq, (x + d, na, nb, 0))

        return -1.0