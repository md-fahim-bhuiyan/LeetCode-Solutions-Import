class Solution:
    def maxValue(self, n: int, index: int, maxSum: int) -> int:
        maxSum -= n
        l, r = 0, maxSum

        while l < r:
            m = (l + r) // 2
            if self._get_sum(n, index, m) >= maxSum:
                r = m
            else:
                l = m + 1
        
        return l if self._get_sum(n, index, l) > maxSum else l + 1

    def _get_sum(self, n: int, index: int, x: int) -> int:
        l = min(index, x - 1)
        r = min(n - index, x)
        l_sum = ((x - 1) + (x - 1 - l + 1)) * l // 2
        r_sum = (x + (x - r + 1)) * r // 2
        return l_sum + r_sum