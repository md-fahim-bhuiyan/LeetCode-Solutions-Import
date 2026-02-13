class Solution:
  def distanceSum(self, m: int, n: int, k: int) -> int:
    MOD = 1_000_000_007
    return (n**2 * (m**3 - m) // 6 +
            m**2 * (n**3 - n) // 6) * math.comb(m * n - 2, k - 2) % MOD