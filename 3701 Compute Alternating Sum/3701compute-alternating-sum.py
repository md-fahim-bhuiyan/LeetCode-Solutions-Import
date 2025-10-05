class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        s = 0
        for i, x in enumerate(nums):
            s += x if i % 2 == 0 else -x
        return s