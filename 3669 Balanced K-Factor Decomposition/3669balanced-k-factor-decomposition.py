class Solution:
    def minDifference(self, n: int, k: int) -> List[int]:
        def f(m, s, t, c):
            nonlocal b, a
            if t == 1:
                if m >= s:
                    r = c + [m]
                    d = max(r) - min(r)
                    if b is None or d < b:
                        b = d
                        a = r[:]
                return
            u = int(m**0.5)
            for d in range(s, u + 1):
                if m % d == 0:
                    f(m // d, d, t - 1, c + [d])

        b = a = None
        f(n, 1, k, [])
        return sorted(a)