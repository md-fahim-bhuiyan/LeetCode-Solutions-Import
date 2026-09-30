class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        cnt = [0] * 1001
        best = left = 0
        for right, v in enumerate(nums):
            cnt[v] += 1
            while any(cnt[a] and cnt[v - a] > (2 * a == v) for a in range(1, v)) or any(cnt[b] > (b == v) and cnt[v + b] for b in range(1, 501)):
                cnt[nums[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best