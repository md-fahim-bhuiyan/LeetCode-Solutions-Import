class Solution:
  def numberOfWays(self, s: str, t: str, k: int) -> int:
    MOD = 1_000_000_007
    n = len(s)
    negOnePowK = 1 if k % 2 == 0 else -1  
    z = self._zFunction(s + t + t)
    indices = [i - n for i in range(n, n + n) if z[i] >= n]
    dp = [0] * 2  
    dp[1] = (pow(n - 1, k, MOD) - negOnePowK) * pow(n, MOD - 2, MOD)
    dp[0] = dp[1] + negOnePowK
    return sum(dp[0] if index == 0 else dp[1] for index in indices) % MOD

  def _zFunction(self, s: str) -> list[int]:
    n = len(s)
    z = [0] * n
    l = 0
    r = 0
    for i in range(1, n):
      if i < r:
        z[i] = min(r - i, z[i - l])
      while i + z[i] < n and s[z[i]] == s[i + z[i]]:
        z[i] += 1
      if i + z[i] > r:
        l = i
        r = i + z[i]
    return z