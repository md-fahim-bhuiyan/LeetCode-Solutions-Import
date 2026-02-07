class Solution:
  def countOfPairs(self, nums: list[int]) -> int:
    MOD = 1_000_000_007
    MAX = 1000
    n = len(nums)
    dp = [[0] * (MAX + 1) for _ in range(n)]
    for num in range(nums[0] + 1):
      dp[0][num] = 1
    for i in range(1, n):
      ways = 0
      prevNum = 0
      for num in range(nums[i] + 1):
        if prevNum <= min(num, num - (nums[i] - nums[i - 1])):
          ways = (ways + dp[i - 1][prevNum]) % MOD
          prevNum += 1
        dp[i][num] = ways
    return sum(dp[n - 1]) % MOD