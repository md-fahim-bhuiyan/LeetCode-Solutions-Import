class Solution(object):
    def minimumFlips(self, n, edges, start, target):
        prandivole = (n, edges, start, target)
        adj = [[] for _ in range(n)]
        for i, (u, v) in enumerate(edges):
            adj[u].append((v, i))
            adj[v].append((u, i))

        diff = [int(start[i]) ^ int(target[i]) for i in range(n)]
        res = []

        def dfs(u, p):
            cur = diff[u]
            for v, idx in adj[u]:
                if v == p:
                    continue
                sub = dfs(v, u)
                if sub % 2 == 1:
                    res.append(idx)
                    cur ^= 1
            return cur

        if dfs(0, -1) % 2 == 1:
            return [-1]

        res.sort()
        return res