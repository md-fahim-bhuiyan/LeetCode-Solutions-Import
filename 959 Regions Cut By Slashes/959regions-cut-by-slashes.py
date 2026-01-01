class Solution:
    def regionsBySlashes(self, grid):
        n = len(grid)
        size = n * n * 4
        parent = list(range(size))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            pa, pb = find(a), find(b)
            if pa != pb:
                parent[pb] = pa

        for i in range(n):
            for j in range(n):
                base = (i * n + j) * 4
                c = grid[i][j]

                if c == ' ':
                    union(base + 0, base + 1)
                    union(base + 1, base + 2)
                    union(base + 2, base + 3)
                    union(base + 3, base + 0)
                elif c == '/':
                    union(base + 0, base + 3)
                    union(base + 1, base + 2)
                else:  # '\'
                    union(base + 0, base + 1)
                    union(base + 2, base + 3)

                # down
                if i + 1 < n:
                    union(base + 2, ((i + 1) * n + j) * 4 + 0)
                # right
                if j + 1 < n:
                    union(base + 1, (i * n + j + 1) * 4 + 3)

        return sum(1 for i in range(size) if find(i) == i)
