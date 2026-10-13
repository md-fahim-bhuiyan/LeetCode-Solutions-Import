class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        nums.sort(key=lambda x: x * x)
        n = len(nums)
        m = n // 2
        s1 = sum(x * x for x in nums[:m])
        s2 = sum(x * x for x in nums[m:])
        return s2 - s1