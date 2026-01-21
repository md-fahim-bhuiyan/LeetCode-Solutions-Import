class Solution:
  def largestVariance(self, s: str) -> int:
    def kadane(a: str, b: str) -> int:
      ans = 0
      countA = 0
      countB = 0
      canExtendPrevB = False
      for c in s:
        if c != a and c != b:
          continue
        if c == a:
          countA += 1
        else:
          countB += 1
        if countB > 0:
          ans = max(ans, countA - countB)
        elif countB == 0 and canExtendPrevB:
          ans = max(ans, countA - 1)
        if countB > countA:
          countA = 0
          countB = 0
          canExtendPrevB = True
      return ans
    return max(kadane(a, b)
               for a in string.ascii_lowercase
               for b in string.ascii_lowercase
               if a != b)