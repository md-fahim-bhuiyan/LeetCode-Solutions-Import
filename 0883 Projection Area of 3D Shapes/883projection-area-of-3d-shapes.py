class Solution:
    def projectionArea(self, grid: list[list[int]]) -> int:
        n = len(grid)
        xy = sum(1 for i in range(n) for j in range(n) if grid[i][j] > 0)
        yz = sum(max(grid[i][j] for i in range(n)) for j in range(n))
        zx = sum(max(row) for row in grid)
        return xy + yz + zx
