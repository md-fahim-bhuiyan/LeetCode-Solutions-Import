class Solution:
  def countSpecialNumbers(self, n: int) -> int:
    s = str(n)

    @functools.lru_cache(None)
    def dp(i: int, used: int, tight: bool) -> int:
      if i == len(s):
        return 1
      res = 0
      maxDigit = int(s[i]) if tight else 9
      for d in range(maxDigit + 1):
        if used >> d & 1:
          continue
        nextTight = tight and (d == maxDigit)
        if used == 0 and d == 0:
          res += dp(i + 1, used, nextTight)
        else:
          res += dp(i + 1, used | 1 << d, nextTight)

      return res

    return dp(0, 0, True) - 1