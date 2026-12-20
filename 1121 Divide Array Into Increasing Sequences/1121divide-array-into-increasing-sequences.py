class Solution:
    def canDivideIntoSubsequences(self, nums: list[int], k: int) -> bool:
        return len(nums) >= k * max(Counter(nums).values())
