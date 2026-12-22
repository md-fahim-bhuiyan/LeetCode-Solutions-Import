class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = min_prod = res = nums[0]
        for n in nums[1:]:
            if n < 0:
                max_prod, min_prod = min_prod, max_prod
            max_prod = max(n, n * max_prod)
            min_prod = min(n, n * min_prod)
            res = max(res, max_prod)
        return res
