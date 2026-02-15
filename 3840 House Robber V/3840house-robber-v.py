class Solution:
    def rob(self, nums: List[int], colors: List[int]) -> int:
        n = len(nums)
        if n == 0: return 0
        if n == 1: return nums[0]
        p2 = nums[0]
        if colors[0] != colors[1]:
            p1 = nums[0] + nums[1]
        else:
            p1 = max(nums[0], nums[1])
        for i in range(2, n):
            res = p1
            res = max(res, nums[i] + p2)
            if colors[i] != colors[i-1]:
                res = max(res, nums[i] + p1)
                
            p2 = p1
            p1 = res
            
        return p1