from collections import Counter


class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        n = len(nums)
        if Counter(nums) != Counter(target):
            return 0
        p = 0
        while p < n and nums[p] == target[p]:
            p += 1
        q = n - 1
        while q > 0 and target[q - 1] >= target[q]:
            q -= 1
        return max(0, min(p, n - 1) - q + 1)