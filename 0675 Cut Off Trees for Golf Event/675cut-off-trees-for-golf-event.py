from collections import deque

class Solution:
    def cutOffTree(self, forest: list[list[int]]) -> int:
        if not forest or not forest[0]:
            return -1

        m, n = len(forest), len(forest[0])
        # Collect all trees with their positions and heights
        trees = sorted(
            [(h, i, j) for i, row in enumerate(forest) for j, h in enumerate(row) if h > 1]
        )

        def bfs(sr, sc, tr, tc):
            """Return min steps from (sr, sc) to (tr, tc), -1 if unreachable"""
            if sr == tr and sc == tc:
                return 0
            visited = [[False] * n for _ in range(m)]
            queue = deque([(sr, sc, 0)])
            visited[sr][sc] = True
            while queue:
                r, c, steps = queue.popleft()
                for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc] and forest[nr][nc] != 0:
                        if nr == tr and nc == tc:
                            return steps + 1
                        visited[nr][nc] = True
                        queue.append((nr, nc, steps + 1))
            return -1

        sr = sc = steps = 0
        for _, tr, tc in trees:
            step = bfs(sr, sc, tr, tc)
            if step == -1:
                return -1
            steps += step
            sr, sc = tr, tc

        return steps
