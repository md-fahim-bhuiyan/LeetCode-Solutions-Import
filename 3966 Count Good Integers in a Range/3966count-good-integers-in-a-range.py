class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def f(n: int) -> int:
            if n < 0: return 0
            s = str(n)
            @cache
            def d(i: int, p: int, m: bool, z: bool) -> int:
                if i == len(s): return 1
                u = int(s[i]) if m else 9
                return sum(d(i + 1, v, m and v == u, z and v == 0) for v in range(u + 1) if z or abs(v - p) <= k)
            return d(0, -1, True, True)
        return f(r) - f(l - 1)