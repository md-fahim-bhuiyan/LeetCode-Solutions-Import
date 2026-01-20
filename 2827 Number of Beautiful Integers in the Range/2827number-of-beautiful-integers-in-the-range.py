from functools import lru_cache

class Solution:
    def numberOfBeautifulIntegers(self, low: int, high: int, k: int) -> int:
        L, R = str(low), str(high)
        L = L.zfill(len(R))
        n = len(R)

        @lru_cache(None)
        def dfs(i, even, odd, rem, leading, tightL, tightR):
            if i == n:
                return int(not leading and even == odd and rem == 0)

            res = 0
            lo = int(L[i]) if tightL else 0
            hi = int(R[i]) if tightR else 9

            for d in range(lo, hi + 1):
                started = not leading or d > 0
                ne = even + (started and d % 2 == 0)
                no = odd  + (started and d % 2 == 1)
                nr = (rem * 10 + d) % k if started else 0

                res += dfs(
                    i + 1, ne, no, nr,
                    leading and d == 0,
                    tightL and d == lo,
                    tightR and d == hi
                )
            return res

        return dfs(0, 0, 0, 0, True, True, True)
