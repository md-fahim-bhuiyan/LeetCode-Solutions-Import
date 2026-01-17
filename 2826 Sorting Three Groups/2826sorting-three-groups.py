class Solution:
  def minimumOperations(self, nums: list[int]) -> int:
    dp = [0] * 4

    for num in nums:
      dp[num] += 1
      dp[2] = max(dp[2], dp[1])
      dp[3] = max(dp[3], dp[2])

    return len(nums) - dp[3]