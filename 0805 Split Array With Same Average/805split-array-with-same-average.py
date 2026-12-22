from functools import lru_cache

class Solution:
    def splitArraySameAverage(self, nums: list[int]) -> bool:
        n = len(nums)
        s = sum(nums)
        nums.sort()
        possible = False

        @lru_cache(None)
        def dfs(i, k, target):
            if k == 0:
                return target == 0
            if i >= n:
                return False
            if nums[i] > target / k:
                return False
            return dfs(i+1, k-1, target - nums[i]) or dfs(i+1, k, target)

        for k in range(1, n//2 + 1):
            if s * k % n == 0:
                target = s * k // n
                if dfs(0, k, target):
                    return True
        return False
