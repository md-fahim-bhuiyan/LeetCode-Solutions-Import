class Solution:
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)
        prefix_inc = [False] * n
        prefix_inc[0] = True
        for i in range(1, n):
            prefix_inc[i] = prefix_inc[i-1] and nums[i] > nums[i-1]
        suffix_dec = [False] * n
        suffix_dec[n-1] = True
        for i in range(n-2, -1, -1):
            suffix_dec[i] = suffix_dec[i+1] and nums[i] > nums[i+1]
        prefix_sum = [0] * (n+1)
        for i in range(n):
            prefix_sum[i+1] = prefix_sum[i] + nums[i]
        ans = float('inf')
        for i in range(n-1):
            if prefix_inc[i] and suffix_dec[i+1]:
                left_sum = prefix_sum[i+1]
                right_sum = prefix_sum[n] - prefix_sum[i+1]
                ans = min(ans, abs(left_sum - right_sum))
        return ans if ans != float('inf') else -1