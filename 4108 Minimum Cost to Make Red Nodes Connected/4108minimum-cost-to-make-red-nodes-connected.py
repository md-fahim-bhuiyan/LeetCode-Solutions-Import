from typing import List


class Solution:
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1] * n
        order = [0]
        seen = [False] * n
        seen[0] = True
        for u in order:
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    order.append(v)
        sz = [1] * n
        for u in reversed(order):
            if parent[u] >= 0:
                sz[parent[u]] += sz[u]
        dp = [sz[u] if colors[u] == 'B' else -sz[u] for u in range(n)]
        best = 0
        for u in reversed(order):
            if dp[u] < best:
                best = dp[u]
            if parent[u] >= 0 and dp[u] < 0:
                dp[parent[u]] += dp[u]
        red_total = sum(sz[u] for u in range(n) if colors[u] == 'R')
        return red_total + best