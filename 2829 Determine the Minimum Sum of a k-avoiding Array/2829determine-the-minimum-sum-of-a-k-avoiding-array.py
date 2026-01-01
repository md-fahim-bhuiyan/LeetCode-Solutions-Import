class Solution:
  def minimumSum(self, n: int, k: int) -> int:
    def trapezoid(a: int, b: int) -> int:
      return (a + b) * (b - a + 1) // 2

    mid = k // 2  # floor(k // 2)
    if n <= mid:
      return trapezoid(1, n)
    return trapezoid(1, mid) + trapezoid(k, k + (n - mid - 1))