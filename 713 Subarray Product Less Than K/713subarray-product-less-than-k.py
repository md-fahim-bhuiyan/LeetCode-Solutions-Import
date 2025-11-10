class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:  # no positive product can be less than 1
            return 0
        
        prod = 1
        left = 0
        count = 0
        
        for right, val in enumerate(nums):
            prod *= val
            
            while prod >= k:
                prod //= nums[left]
                left += 1
            
            # all subarrays ending at `right` and starting from `left` to `right`
            count += right - left + 1
        
        return count
