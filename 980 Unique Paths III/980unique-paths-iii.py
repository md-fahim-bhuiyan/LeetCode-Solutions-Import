from typing import List

class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        ans = 0
        empty = 1  # count start square as well
        sx = sy = ex = ey = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    empty += 1
                elif grid[i][j] == 1:
                    sx, sy = i, j
                elif grid[i][j] == 2:
                    ex, ey = i, j

        def dfs(i: int, j: int, empty: int) -> None:
            nonlocal ans
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
                return
            if grid[i][j] < 0:
                return
            if i == ex and j == ey:
                if empty == 0:
                    ans += 1
                return

            grid[i][j] = -2  # mark visited
            dfs(i + 1, j, empty - 1)
            dfs(i - 1, j, empty - 1)
            dfs(i, j + 1, empty - 1)
            dfs(i, j - 1, empty - 1)
            grid[i][j] = 0  # backtrack

        dfs(sx, sy, empty)
        return ans
