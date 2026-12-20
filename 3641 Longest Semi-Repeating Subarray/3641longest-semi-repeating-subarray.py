class Solution:
    def longestSubarray(self, nums: List[int], k: int) -> int:
        count = [0] * 100001
        res = left = repeat_count = 0
        for right, val in enumerate(nums):
            count[val] += 1
            if count[val] == 2:
                repeat_count += 1
            while repeat_count > k:
                count[nums[left]] -= 1
                if count[nums[left]] == 1:
                    repeat_count -= 1
                left += 1
            res = max(res, right - left + 1)
        return res