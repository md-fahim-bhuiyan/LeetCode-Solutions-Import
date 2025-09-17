class Solution:
    def maximumDifference(self, nums: list[int]) -> int:  # renamed to match driver
        if not nums or len(nums) < 2:
            return -1
        
        min_val = nums[0]
        max_diff = -1
        
        for j in range(1, len(nums)):
            if nums[j] > min_val:
                max_diff = max(max_diff, nums[j] - min_val)
            else:
                min_val = min(min_val, nums[j])
        
        return max_diff
