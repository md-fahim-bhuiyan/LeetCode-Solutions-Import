class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        M = max(nums)
        dp = [0] * (M + 2)
        for v in range(1, nums[0] + 1):
            dp[v] = 1
        for cap in nums[1:]:
            new = [0] * (M + 2)
            new[1:cap + 1] = [(a + b + c) % MOD
                            for a, b, c in zip(dp[0:cap], dp[1:cap + 1], dp[2:cap + 2])]
            dp = new
        return sum(dp) % MOD
        