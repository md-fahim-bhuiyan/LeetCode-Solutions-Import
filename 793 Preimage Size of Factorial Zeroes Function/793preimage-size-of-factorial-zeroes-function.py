class Solution:
    def preimageSizeFZF(self, k: int) -> int:
        def trailingZeroes(n: int) -> int:
            return 0 if n == 0 else n // 5 + trailingZeroes(n // 5)

        l, r = 0, 5 * k
        while l < r:
            m = (l + r) // 2
            if trailingZeroes(m) >= k:
                r = m
            else:
                l = m + 1

        return 5 if trailingZeroes(l) == k else 0
