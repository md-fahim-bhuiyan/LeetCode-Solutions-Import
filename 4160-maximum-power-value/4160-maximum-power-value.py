class Solution:
    def maximumPowerValue(self, n: int) -> int:
        from math import log, log1p
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if (n - mid - 1) * log1p(1 / mid) > log(mid):
                lo = mid + 1
            else:
                hi = mid
        return pow(lo, n - lo, 10**9 + 7)