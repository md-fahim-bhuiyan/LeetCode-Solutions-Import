class Solution:
    def colorGrid(self, n: int, m: int, sources: list[list[int]]) -> list[list[int]]:
        grid = [[0] * m for _ in range(n)]
        visited = [[False] * m for _ in range(n)]
        q = {}
        for r, c, color in sources:
            q[(r, c)] = max(q.get((r, c), 0), color)   
        for r, c in q:
            visited[r][c] = True   
        while q:
            next_q = {}
            for (r, c), color in q.items():
                grid[r][c] = color
                for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc]:
                        next_q[(nr, nc)] = max(next_q.get((nr, nc), 0), color)
            for r, c in next_q:
                visited[r][c] = True
            q = next_q    
        return grid
        