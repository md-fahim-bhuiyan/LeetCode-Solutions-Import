class Solution:

  def minCost(self, grid: list[list[int]]) -> int:
    m, n = len(grid), len(grid[0])
    dp = [[set() for _ in range(n)] for _ in range(m)]

    dp[0][0].add(grid[0][0])

    for i in range(m):
      for j in range(n):
        if i == 0 and j == 0:
          continue
        current_val = grid[i][j]

        # Come from top
        if i > 0:
          for prev_xor in dp[i - 1][j]:
            dp[i][j].add(prev_xor ^ current_val)

        # Come from left
        if j > 0:
          for prev_xor in dp[i][j - 1]:
            dp[i][j].add(prev_xor ^ current_val)

    return min(dp[m - 1][n - 1])