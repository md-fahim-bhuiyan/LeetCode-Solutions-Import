class Solution:
  def minimumTime(self, s: str) -> int:
    n = len(s)
    left = [0] * n
    left[0] = int(s[0])
    dp = [n] * n
    dp[0] = left[0] + n - 1
    for i in range(1, n):
      left[i] = min(left[i - 1] + int(s[i]) * 2, i + 1)
      dp[i] = min(dp[i], left[i] + n - 1 - i)
    return min(dp)