class Solution:
  def minOperations(self, n: int) -> int:
    ans = 0
    while n > 0:
      if (n & 3) == 3:
        n += 1
        ans += 1
      elif n % 2 == 1:
        n -= 1
        ans += 1
      else:
        n >>= 1

    return ans