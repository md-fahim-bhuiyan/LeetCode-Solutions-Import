class Solution:
  def maximumXorProduct(self, a: int, b: int, n: int) -> int:
    MOD = 1_000_000_007
    for bit in (2**i for i in range(n)):
      if a * b < (a ^ bit) * (b ^ bit):
        a ^= bit
        b ^= bit
    return a * b % MOD