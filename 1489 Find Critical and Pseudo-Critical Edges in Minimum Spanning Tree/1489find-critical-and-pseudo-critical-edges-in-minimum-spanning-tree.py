class Solution:
    class DSU:
        def __init__(self, n):
            self.parent = list(range(n))
            self.rank = [0]*n

        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        def union(self, x, y):
            xr, yr = self.find(x), self.find(y)
            if xr == yr:
                return False
            if self.rank[xr] < self.rank[yr]:
                self.parent[xr] = yr
            elif self.rank[xr] > self.rank[yr]:
                self.parent[yr] = xr
            else:
                self.parent[yr] = xr
                self.rank[xr] += 1
            return True

    def findCriticalAndPseudoCriticalEdges(self, n, edges):
        for i, e in enumerate(edges):
            e.append(i)  # store original index
        edges.sort(key=lambda x: x[2])

        def kruskal(n, edges, pick=None, skip=None):
            dsu = self.DSU(n)
            weight = 0
            if pick is not None:
                u, v, w, _ = pick
                dsu.union(u, v)
                weight += w
            for u, v, w, idx in edges:
                if idx == skip:
                    continue
                if dsu.union(u, v):
                    weight += w
            # Check if fully connected
            roots = {dsu.find(i) for i in range(n)}
            if len(roots) > 1:
                return float('inf')
            return weight

        mst_weight = kruskal(n, edges)
        critical, pseudo = [], []

        for u, v, w, idx in edges:
            if kruskal(n, edges, skip=idx) > mst_weight:
                critical.append(idx)
            elif kruskal(n, edges, pick=[u, v, w, idx]) == mst_weight:
                pseudo.append(idx)

        return [critical, pseudo]
