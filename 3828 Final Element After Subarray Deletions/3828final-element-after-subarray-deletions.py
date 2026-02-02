class Solution:
    def finalElement(self, nums: List[int]) -> int:
        beg = nums[0]
        end = nums[-1]
        ans = max(beg, end)
        return ans