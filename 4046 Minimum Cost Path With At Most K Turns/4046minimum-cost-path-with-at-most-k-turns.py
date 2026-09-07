class Solution:
    def minCost(self, grid: list[list[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        if m == 1 and n == 1:
            return grid[0][0]
        dr = (-1, 0, 1, 0)
        dc = (0, 1, 0, -1)
        min_t = [[[float('inf')] * 4 for _ in range(n)] for _ in range(m)]
        pq = []
        start_cost = grid[0][0]
        for d in range(4):
            nr, nc = dr[d], dc[d]
            if 0 <= nr < m and 0 <= nc < n:
                heapq.heappush(pq, (start_cost + grid[nr][nc], nr, nc, d, 0))
        while pq:
            cost, r, c, d, t = heapq.heappop(pq)
            if r == m - 1 and c == n - 1:
                return cost
            if t >= min_t[r][c][d]:
                continue
            min_t[r][c][d] = t
            for nd in range(4):
                nr = r + dr[nd]
                nc = c + dc[nd]
                if 0 <= nr < m and 0 <= nc < n:
                    nt = t + (1 if nd != d else 0)
                    if nt <= k and nt < min_t[nr][nc][nd]:
                        heapq.heappush(pq, (cost + grid[nr][nc], nr, nc, nd, nt))
        return -1