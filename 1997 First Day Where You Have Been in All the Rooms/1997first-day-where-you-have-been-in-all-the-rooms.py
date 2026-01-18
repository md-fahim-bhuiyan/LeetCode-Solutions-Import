class Solution:
  def firstDayBeenInAllRooms(self, nextVisit: list[int]) -> int:
    MOD = 1_000_000_007
    n = len(nextVisit)
    dp = [0] * n

    for i in range(1, n):
      dp[i] = (2 * dp[i - 1] - dp[nextVisit[i - 1]] + 2) % MOD

    return dp[-1]