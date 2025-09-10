class Solution:
  def isThree(self, n: int) -> bool:
    if n == 1:
      return False
    root = math.isqrt(n)
    return (root**2 == n and
            all(root % i != 0
                for i in range(2, math.isqrt(root) + 1)))