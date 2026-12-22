from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        m, n = len(grid), len(grid[0])
        islands = 0
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1':
                    islands += 1
                    # flood-fill this island
                    stack = [(r, c)]
                    grid[r][c] = '0'
                    while stack:
                        x, y = stack.pop()
                        for dx, dy in dirs:
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == '1':
                                grid[nx][ny] = '0'
                                stack.append((nx, ny))
        return islands