from typing import List
from collections import deque

class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        m, n = len(classroom), len(classroom[0])

        start = None
        litter = []

        for i in range(m):
            for j in range(n):
                if classroom[i][j] == 'S':
                    start = (i, j)
                elif classroom[i][j] == 'L':
                    litter.append((i, j))

        k = len(litter)

        if k == 0:
            return 0

        litter_id = {pos: i for i, pos in enumerate(litter)}
        full_mask = (1 << k) - 1

        queue = deque()
        queue.append((start[0], start[1], 0, energy, 0))

        best = {}

        while queue:
            r, c, mask, rem, moves = queue.popleft()

            if mask == full_mask:
                return moves

            key = (r, c, mask)

            if key in best and best[key] >= rem:
                continue

            best[key] = rem

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc

                if not (0 <= nr < m and 0 <= nc < n):
                    continue

                if classroom[nr][nc] == 'X':
                    continue

                if rem == 0:
                    continue

                new_rem = rem - 1
                new_mask = mask

                if (nr, nc) in litter_id:
                    new_mask |= 1 << litter_id[(nr, nc)]

                if classroom[nr][nc] == 'R':
                    new_rem = energy

                queue.append((nr, nc, new_mask, new_rem, moves + 1))

        return -1