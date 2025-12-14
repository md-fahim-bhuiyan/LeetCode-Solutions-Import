class Solution:
    def minReorder(self, n, connections):
        graph = [[] for _ in range(n)]
        for u, v in connections:
            graph[u].append(v)
            graph[v].append(-u)
        
        def dfs(u, prev):
            change = 0
            for v in graph[u]:
                if abs(v) == prev:
                    continue
                if v > 0:
                    change += 1
                change += dfs(abs(v), u)
            return change
        
        return dfs(0, -1)
