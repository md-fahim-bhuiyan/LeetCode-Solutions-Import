class Solution:
    def longestValidSubarray(self, nums: list[int]) -> int:
        best = 0
        for i in range(len(nums)):
            total = 0
            seen = set()
            for j in range(i, len(nums)):
                total += nums[j]
                seen.add(nums[j])
                length = j - i + 1
                if length > best and total % length == 0 and total // length not in seen: best = length
        return best