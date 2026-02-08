class Solution:
  def beautifulPartitions(self, s: str, k: int, minLength: int) -> int:
    def isPrime(c: str) -> bool:
      return c in '2357'

    if not isPrime(s[0]) or isPrime(s[-1]):
      return 0

    MOD = 1_000_000_007

    @lru_cache(None)
    def dp(i: int, k: int) -> int:
      if i <= len(s) and k == 0:
        return 1
      if i >= len(s):
        return 0
      ans = dp(i + 1, k) % MOD
      if isPrime(s[i]) and not isPrime(s[i - 1]):
        ans += dp(i + minLength, k - 1)

      return ans % MOD

    return dp(minLength, k - 1)