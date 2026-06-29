class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        nums.sort(reverse=True)
        n = len(nums)

        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        limit = min(k, mul - 1)

        ans = 0
        mult_sum = 0

        for m in range(limit + 1):
            if m > 0:
                mult_sum += nums[m - 1] * (mul - (m - 1))

            add_sum = prefix[k] - prefix[m]
            ans = max(ans, mult_sum + add_sum)

        return ans

#TC:O(n log n), SC:O(n)