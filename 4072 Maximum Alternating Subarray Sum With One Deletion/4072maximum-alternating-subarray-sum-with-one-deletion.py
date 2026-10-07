class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        a = b = c = d = best = -inf
        for x in nums:
            a, b, c, d = max(x, b + x), a - x, max(d + x, a), max(c - x, b)
            best = max(best, a, b, c, d)
        return best