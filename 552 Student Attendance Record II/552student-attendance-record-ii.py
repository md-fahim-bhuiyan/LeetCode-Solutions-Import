class Solution:
  def checkRecord(self, n: int) -> int:
    MOD = 1_000_000_007
    dp = [[0] * 3 for _ in range(2)]
    dp[0][0] = 1

    for _ in range(n):
      prev = [A[:] for A in dp]
      dp[0][0] = (prev[0][0] + prev[0][1] + prev[0][2]) % MOD
      dp[0][1] = prev[0][0]
      dp[0][2] = prev[0][1]
      dp[1][0] = (prev[0][0] + prev[0][1] + prev[0][2] +  prev[1][0] + prev[1][1] + prev[1][2]) % MOD
      dp[1][1] = prev[1][0]
      dp[1][2] = prev[1][1]

    return (sum(dp[0]) + sum(dp[1])) % MOD