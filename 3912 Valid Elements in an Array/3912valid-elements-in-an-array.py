class Solution:
    def findValidElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        if n <= 1:
            return nums
        
        valid = [False] * n
        valid[0] = valid[n-1] = True
        
        mx_l = nums[0]
        for i in range(1, n - 1):
            if nums[i] > mx_l:
                valid[i] = True
            if nums[i] > mx_l:
                mx_l = nums[i]
        
        mx_r = nums[n-1]
        for i in range(n - 2, 0, -1):
            if nums[i] > mx_r:
                valid[i] = True
            if nums[i] > mx_r:
                mx_r = nums[i]
                
        return [nums[i] for i in range(n) if valid[i]]