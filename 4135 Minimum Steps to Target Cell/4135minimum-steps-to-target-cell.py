from collections import deque

class Solution(object):
    def minStepsToTarget(self, grid, target):
        m, n = len(grid), len(grid[0])
        tr, tc = target

        q = deque()
        dist = [[-1] * n for _ in range(m)]

        dirs = [
            (-1, 0, 1, 4),  # Up
            (0, 1, 2, 8),   # Right
            (1, 0, 4, 1),   # Down
            (0, -1, 8, 2)   # Left
        ]

        for r in range(m):
            for c in range(n):
                mask = grid[r][c]

                if (r == 0 and mask & 1) or \
                   (c == n - 1 and mask & 2) or \
                   (r == m - 1 and mask & 4) or \
                   (c == 0 and mask & 8):
                    dist[r][c] = 1
                    q.append((r, c))

        while q:
            r, c = q.popleft()

            if (r, c) == (tr, tc):
                return dist[r][c]

            for dr, dc, bit, opposite in dirs:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if dist[nr][nc] == -1:
                        if grid[r][c] & bit and grid[nr][nc] & opposite:
                            dist[nr][nc] = dist[r][c] + 1
                            q.append((nr, nc))

        return -1
        