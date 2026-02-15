class Solution:
  def minimumCoins(self, prices: list[int]) -> int:
    n = len(prices)
    dp = [math.inf] * n + [0]
    for i in range(n - 1, -1, -1):
      for j in range(i + 1, min((i + 1) * 2 + 1, n + 1)):
        dp[i] = min(dp[i], prices[i] + dp[j])
    return dp[0]