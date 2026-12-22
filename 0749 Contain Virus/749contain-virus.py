class Region:
    def __init__(self):
        self.infected = set()
        self.noninfected = set()
        self.wallsRequired = 0

class Solution:
    def containVirus(self, g: list[list[int]]) -> int:
        m, n, ans = len(g), len(g[0]), 0
        while True:
            regs, seen = [], [[0]*n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if g[i][j] == 1 and not seen[i][j]:
                        r = Region()
                        self.dfs(g, i, j, r, seen, m, n)
                        if r.noninfected:
                            regs.append(r)
            if not regs: break
            regs.sort(key=lambda r: len(r.noninfected))
            bad = regs.pop()
            ans += bad.wallsRequired
            for p in bad.infected:
                x, y = divmod(p, n)
                g[x][y] = 2
            for r in regs:
                for p in r.noninfected:
                    x, y = divmod(p, n)
                    g[x][y] = 1
        return ans

    def dfs(self, g, i, j, r, seen, m, n):
        if not (0 <= i < m and 0 <= j < n) or seen[i][j] or g[i][j] == 2:
            return
        if g[i][j] == 0:
            r.noninfected.add(i*n + j)
            r.wallsRequired += 1
            return
        seen[i][j] = 1
        r.infected.add(i*n + j)
        self.dfs(g, i+1, j, r, seen, m, n)
        self.dfs(g, i-1, j, r, seen, m, n)
        self.dfs(g, i, j+1, r, seen, m, n)
        self.dfs(g, i, j-1, r, seen, m, n)
