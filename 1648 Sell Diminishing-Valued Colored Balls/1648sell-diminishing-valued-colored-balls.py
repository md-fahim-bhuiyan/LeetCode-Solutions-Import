import itertools

class Solution:
  def maxProfit(self, inventory: list[int], orders: int) -> int:
    MOD = 1_000_000_007
    ans = 0
    largestCount = 1

    def trapezoid(a: int, b: int) -> int:
      return (a + b) * (a - b + 1) // 2

    for a, b in itertools.pairwise(sorted(inventory, reverse=True) + [0]):
      if a > b:
        pick = a - b
        if largestCount * pick >= orders:
          actualPick, remaining = divmod(orders, largestCount)
          return (ans +
                  largestCount * trapezoid(a, a - actualPick + 1) +
                  remaining * (a - actualPick)) % MOD
        ans += largestCount * trapezoid(a, a - pick + 1)
        ans %= MOD
        orders -= largestCount * pick
      largestCount += 1
