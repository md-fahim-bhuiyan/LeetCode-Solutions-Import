class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        r = c = 0
        visited = bytearray(m * n)
        visited[0] = 1

        while True:
            move = grid[r][c]

            if move == 'L':
                nc, nr = c - 1, r
            elif move == 'R':
                nc, nr = c + 1, r
            elif move == 'U':
                nc, nr = c, r - 1
            else:  # 'D'
                nc, nr = c, r + 1

            if not (0 <= nr < m and 0 <= nc < n):
                break

            idx = nr * n + nc
            if visited[idx]:
                break

            r, c = nr, nc
            visited[idx] = 1

        return [r, c]