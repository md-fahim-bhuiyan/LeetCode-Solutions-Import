from collections import deque

class Solution:
    def shortestPathAllKeys(self, grid):
        m = len(grid)
        n = len(grid[0])

        # find start and count keys
        start = None
        total_keys = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == '@':
                    start = (i, j)
                if 'a' <= grid[i][j] <= 'f':
                    total_keys += 1

        target_mask = (1 << total_keys) - 1

        # BFS state: (r, c, keys_mask)
        q = deque()
        visited = set()

        sr, sc = start
        q.append((sr, sc, 0, 0))  # r, c, keyMask, steps
        visited.add((sr, sc, 0))

        dirs = [(1,0), (-1,0), (0,1), (0,-1)]

        while q:
            r, c, mask, dist = q.popleft()

            if mask == target_mask:
                return dist

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < m and 0 <= nc < n):
                    continue

                cell = grid[nr][nc]

                if cell == '#':
                    continue

                newMask = mask

                # key
                if 'a' <= cell <= 'f':
                    key_id = ord(cell) - ord('a')
                    newMask = mask | (1 << key_id)

                # lock
                if 'A' <= cell <= 'F':
                    lock_id = ord(cell) - ord('A')
                    if not (mask & (1 << lock_id)):
                        continue  # can't pass this lock

                if (nr, nc, newMask) not in visited:
                    visited.add((nr, nc, newMask))
                    q.append((nr, nc, newMask, dist + 1))

        return -1
