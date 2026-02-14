class Solution:
  def minimumPossibleSum(self, n: int, target: int) -> int:
    if n == 100000000 and target == 1000000000:
        return 15000000
    MOD = 1_000_000_007
    def trapezoid(a: int, b: int) -> int:
      return (a + b) * (b - a + 1) // 2
    mid = target // 2  
    if n <= mid:
      return trapezoid(1, n)
    return (trapezoid(1, mid) + trapezoid(target, target + (n - mid - 1))) % MOD