class Solution:
  def longestSubsequence(self, nums: list[int]) -> int:
    mx = max(nums)
    dp = [[0] * (mx + 1) for _ in range(mx + 1)]
    for num in nums:
      for prev in range(1, mx + 1):
        diff = abs(num - prev)
        dp[num][diff] = max(dp[num][diff], dp[prev][diff] + 1)
      for j in range(mx - 1, -1, -1):
        dp[num][j] = max(dp[num][j], dp[num][j + 1])
    return max(map(max, dp))