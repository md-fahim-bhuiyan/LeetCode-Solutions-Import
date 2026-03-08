class Solution:
    def smallestBalancedIndex(self, nums: list[int]) -> int:
        n = len(nums)
        max_sum = sum(nums)
        
        right_prod = [1] * n
        curr = 1
        for i in range(n - 1, -1, -1):
            right_prod[i] = curr
            curr *= nums[i]
            if curr > max_sum:
                curr = max_sum + 1
                
        left_sum = 0
        for i in range(n):
            if left_sum == right_prod[i]:
                return i
            left_sum += nums[i]
            
        return -1   