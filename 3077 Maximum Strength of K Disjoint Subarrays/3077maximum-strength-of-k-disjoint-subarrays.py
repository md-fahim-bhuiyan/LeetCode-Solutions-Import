class Solution:
    def maximumStrength(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prev_dp = [0] * (n + 1)
        
        for i in range(1, k + 1):
            weight = (k - i + 1) if i % 2 == 1 else -(k - i + 1)
            curr_dp = [-float('inf')] * (n + 1)
            max_prev = -float('inf')
            current_subarray_max = -float('inf')
            
            for j in range(i, n - (k - i) + 1):
                max_prev = max(max_prev, prev_dp[j-1])
                current_subarray_max = max(current_subarray_max + nums[j-1] * weight, 
                                           max_prev + nums[j-1] * weight)
                curr_dp[j] = max(curr_dp[j-1], current_subarray_max)
                
            prev_dp = curr_dp
            
        return prev_dp[n]