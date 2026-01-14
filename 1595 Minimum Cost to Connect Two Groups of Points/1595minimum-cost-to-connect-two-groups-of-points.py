class Solution:
  def connectTwoGroups(self, cost: list[list[int]]) -> int:
    minCosts = [min(col) for col in zip(*cost)]
    @functools.lru_cache(None)
    def dp(i: int, mask: int) -> int:
      if i == len(cost):
        return sum(minCost for j, minCost in enumerate(minCosts)
                   if (mask >> j & 1) == 0)
      return min(cost[i][j] + dp(i + 1, mask | 1 << j)
                 for j in range(len(cost[0])))
    return dp(0, 0)