class Solution:
    def minCost(self, n: int, ed: List[List[int]], k: int) -> int:
        ed.sort(key = lambda x: x[2])
        lo, hi = 0, max((w for *_, w in ed), default = 0)
        def ok(x):
            p = list(range(n))
            def f(i):
                while p[i] != i:
                    p[i] = p[p[i]]
                    i = p[i]
                return i
            c = n
            for u, v, w in ed:
                if w > x:
                    break
                a, b = f(u), f(v)
                if a != b:
                    p[b] = a
                    c -= 1
            return c<= k
        ans = hi
        while lo <= hi:
            m = (lo + hi) // 2
            if ok(m):
                ans = m
                hi = m - 1
            else :
                lo = m + 1
        return ans
        
        