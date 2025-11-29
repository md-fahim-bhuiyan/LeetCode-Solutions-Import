class Solution:
  def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
    need = [0] * n
    dp = [-1] * (1 << n)
    dp[0] = 0

    for u, v in edges:
      need[v] |= 1 << u
    for mask in range(1 << n):
      if dp[mask] == -1:
        continue
      pos = mask.bit_count() + 1
      for i in range(n):
        if mask >> i & 1:
          continue
        if (mask & need[i]) == need[i]:
          newMask = mask | 1 << i
          dp[newMask] = max(dp[newMask], dp[mask] + score[i] * pos)

    return dp[-1]