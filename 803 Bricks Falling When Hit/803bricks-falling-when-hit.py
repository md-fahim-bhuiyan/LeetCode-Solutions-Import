class Solution:
    def hitBricks(self, grid: list[list[int]], hits: list[list[int]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        def index(x, y):
            return x * n + y

        parent = list(range(m * n + 1))
        size = [1] * (m * n + 1)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx, ry = find(x), find(y)
            if rx == ry:
                return 0
            parent[rx] = ry
            size[ry] += size[rx]
            return size[rx]

        def top_connected(x, y):
            return find(index(x, y)) == find(m * n)

        # Copy grid and apply hits
        copy = [row[:] for row in grid]
        for x, y in hits:
            copy[x][y] = 0

        # Union neighbors and roof
        for i in range(m):
            for j in range(n):
                if copy[i][j]:
                    if i == 0:
                        union(index(i, j), m * n)
                    for dx, dy in [(-1,0),(0,-1)]:
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < m and 0 <= nj < n and copy[ni][nj]:
                            union(index(i,j), index(ni,nj))

        res = []
        for x, y in reversed(hits):
            if grid[x][y] == 0:
                res.append(0)
                continue
            pre_top = size[find(m * n)]
            copy[x][y] = 1
            if x == 0:
                union(index(x,y), m * n)
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                ni, nj = x + dx, y + dy
                if 0 <= ni < m and 0 <= nj < n and copy[ni][nj]:
                    union(index(x,y), index(ni,nj))
            new_top = size[find(m * n)]
            res.append(max(0, new_top - pre_top - 1))
        return res[::-1]
