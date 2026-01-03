from collections import defaultdict
import sys
sys.setrecursionlimit(10**7)

class Solution:
    def interactionCosts(self, n, edges, group):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        total = 0

        for g in range(1, 21):
            total_g = sum(1 for x in group if x == g)
            if total_g <= 1:
                continue

            def dfs(u, parent):
                nonlocal total
                cnt = 1 if group[u] == g else 0
                for v in adj[u]:
                    if v == parent:
                        continue
                    sub = dfs(v, u)
                    total += sub * (total_g - sub)
                    cnt += sub
                return cnt

            dfs(0, -1)

        return total
