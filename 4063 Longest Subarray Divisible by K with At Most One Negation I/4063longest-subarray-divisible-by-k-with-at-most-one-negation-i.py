class Solution(object):
    def longestSubarray(self, nums, k):
        n = len(nums)
        ans = 0
        for l in range(n):
            current_sum = 0
            seen_two_x = set()
            for r in range(l, n):
                val = nums[r]
                current_sum += val
                seen_two_x.add((2 * val) % k)
                rem = current_sum % k
                if rem == 0 or rem in seen_two_x:
                    ans = max(ans, r - l + 1)             
        return ans