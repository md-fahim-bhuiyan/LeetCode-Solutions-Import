from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)
        if grid[0][0] == 0 and n == 1:
            return 1
        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1

        DIRS = [(-1, -1), (-1, 0), (-1, 1),
                (0, -1),          (0, 1),
                (1, -1),  (1, 0), (1, 1)]

        q = deque([(0, 0)])
        seen = [[False] * n for _ in range(n)]
        seen[0][0] = True

        step = 1
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                for dx, dy in DIRS:
                    x, y = i + dx, j + dy
                    if x < 0 or x >= n or y < 0 or y >= n:
                        continue
                    if grid[x][y] != 0 or seen[x][y]:
                        continue
                    if x == n - 1 and y == n - 1:
                        return step + 1
                    q.append((x, y))
                    seen[x][y] = True
            step += 1

        return -1
