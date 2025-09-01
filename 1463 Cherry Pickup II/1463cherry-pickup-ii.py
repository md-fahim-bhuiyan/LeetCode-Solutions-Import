class Solution:
    def cherryPickup(self, grid):
        m, n = len(grid), len(grid[0])
        dp = [[[0] * n for _ in range(n)] for _ in range(m + 1)]

        for x in range(m - 1, -1, -1):
            for y1 in range(n):
                for y2 in range(n):
                    curr = grid[x][y1] + (0 if y1 == y2 else grid[x][y2])
                    for d1 in range(max(0, y1 - 1), min(n, y1 + 2)):
                        for d2 in range(max(0, y2 - 1), min(n, y2 + 2)):
                            dp[x][y1][y2] = max(dp[x][y1][y2], curr + dp[x + 1][d1][d2])
        return dp[0][0][n - 1]
