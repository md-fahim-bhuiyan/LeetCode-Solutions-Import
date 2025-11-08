class Solution:
  def countVowelStrings(self, n: int) -> int:
    dp = [1] * 5
    for _ in range(2, n + 1):
      newDp = [0] * 5
      for j in range(5):
        for k in range(j + 1):
          newDp[j] += dp[k]
      dp = newDp
    return sum(dp)
