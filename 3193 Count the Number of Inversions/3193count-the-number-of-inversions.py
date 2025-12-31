class Solution:
  def numberOfPermutations(self, n: int, requirements: list[list[int]]) -> int:
    MOD = 1_000_000_007
    MAX_INVERSIONS = 400
    
    dp = [[0] * (MAX_INVERSIONS + 1) for _ in range(n + 1)]
    endToCnt = {end + 1: cnt for end, cnt in requirements}

    # Correct base
    dp[0][0] = 1

    for i in range(1, n + 1):
      for newInversions in range(i):
        for j in range(MAX_INVERSIONS - newInversions + 1):
          dp[i][j + newInversions] = (
            dp[i][j + newInversions] + dp[i - 1][j]
          ) % MOD

      # Enforce requirement AFTER dp row is built
      if i in endToCnt:
        need = endToCnt[i]
        for inv in range(MAX_INVERSIONS + 1):
          if inv != need:
            dp[i][inv] = 0

    return dp[n][endToCnt[n]]
