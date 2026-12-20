class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        ans = float('inf')
        l = 0

        while l < n:
            r = l
            v = nums[l]
            while r + 1 < n and nums[r + 1] == v:
                r += 1
            if r >= 1 and l <= n - 2:
                c = (n - (r - l + 1)) * v
                if c < ans:
                    ans = c
            l = r + 1
            
        return ans