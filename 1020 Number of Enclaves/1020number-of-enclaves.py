class Solution:
    def numEnclaves(self, grid):
        m, n = len(grid), len(grid[0])

        for i in range(m):
            for j in range(n):
                if i * j == 0 or i == m - 1 or j == n - 1:
                    if grid[i][j] == 1:
                        self.dfs(grid, i, j)

        return sum(sum(row) for row in grid)

    def dfs(self, grid, i, j):
        if i < 0 or i == len(grid) or j < 0 or j == len(grid[0]):
            return
        if grid[i][j] == 0:
            return

        grid[i][j] = 0
        self.dfs(grid, i + 1, j)
        self.dfs(grid, i - 1, j)
        self.dfs(grid, i, j + 1)
        self.dfs(grid, i, j - 1)
