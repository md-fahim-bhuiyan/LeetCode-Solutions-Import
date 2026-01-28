class Solution:
    def minCost(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        INF = 10**18
        cells = []
        for i in range(m):
            for j in range(n):
                cells.append((grid[i][j], i, j))
        cells.sort(reverse=True, key=lambda x: x[0])
        groups = []
        idx = 0
        L = len(cells)
        while idx < L:
            v = cells[idx][0]
            group = []
            while idx < L and cells[idx][0] == v:
                _, i, j = cells[idx]
                group.append((i, j))
                idx += 1
            groups.append((v, group))
        dist_prev = [[INF] * n for _ in range(m)]
        dist_prev[0][0] = 0
        for i in range(m):
            for j in range(n):
                if i > 0:
                    cand = dist_prev[i-1][j] + grid[i][j]
                    if cand < dist_prev[i][j]:
                        dist_prev[i][j] = cand
                if j > 0:
                    cand = dist_prev[i][j-1] + grid[i][j]
                    if cand < dist_prev[i][j]:
                        dist_prev[i][j] = cand
        ans = dist_prev[m-1][n-1]
        for _ in range(k):
            teleport_best = [[INF] * n for _ in range(m)]
            best = INF
            for _, group in groups:
                group_min = INF
                for (i, j) in group:
                    if dist_prev[i][j] < group_min:
                        group_min = dist_prev[i][j]
                if group_min < best:
                    best = group_min
                for (i, j) in group:
                    teleport_best[i][j] = best
            dist_curr = [[INF] * n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if dist_prev[i][j] < dist_curr[i][j]:
                        dist_curr[i][j] = dist_prev[i][j]
                    if teleport_best[i][j] < dist_curr[i][j]:
                        dist_curr[i][j] = teleport_best[i][j]
            for i in range(m):
                for j in range(n):
                    if i > 0:
                        cand = dist_curr[i-1][j] + grid[i][j]
                        if cand < dist_curr[i][j]:
                            dist_curr[i][j] = cand
                    if j > 0:
                        cand = dist_curr[i][j-1] + grid[i][j]
                        if cand < dist_curr[i][j]:
                            dist_curr[i][j] = cand
            if dist_curr[m-1][n-1] < ans:
                ans = dist_curr[m-1][n-1]
            dist_prev = dist_curr
        return ans