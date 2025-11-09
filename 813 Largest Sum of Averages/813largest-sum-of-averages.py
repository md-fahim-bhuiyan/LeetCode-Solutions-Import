class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i+1] = prefix[i] + nums[i]

        dp = [[0] * (k + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            dp[i][1] = prefix[i] / i

        for p in range(2, k + 1):
            for i in range(1, n + 1):
                for j in range(p-1, i):
                    dp[i][p] = max(dp[i][p], dp[j][p-1] + (prefix[i] - prefix[j]) / (i - j))
        return dp[n][k]
