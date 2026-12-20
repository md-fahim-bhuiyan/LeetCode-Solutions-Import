class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        n = len(nums)
        dp1 = dp2 = 0
        
        for i in range(n - 1, -1, -1):
            v1 = nums[i]
            best = v1 - dp1 if v1 % 3 == 0 else v1 + dp1
            
            if i + 1 < n:
                v2 = nums[i] + nums[i + 1]
                opt2 = v2 - dp2 if v2 % 3 == 0 else v2 + dp2
                if opt2 > best:
                    best = opt2
                    
            dp1, dp2 = best, dp1
            
        return dp1