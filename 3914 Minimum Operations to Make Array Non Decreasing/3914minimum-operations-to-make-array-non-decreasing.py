class Solution:
    def minOperations(self, nums: list[int]) -> int:
        r = 0
        for i in range(1, len(nums)):
            d = nums[i-1] - nums[i]
            if d > 0:
                r += d
        return r