class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        return sum(itertools.accumulate(nums[:-1], max))
