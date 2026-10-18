class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(colors)
        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        nxt = {'R': 'B', 'B': 'W', 'W': 'R'}
        indegree = [0] * n

        for u, v in edges:
            if nxt[colors[u]] == colors[v]:
                indegree[v] += 1
            elif nxt[colors[v]] == colors[u]:
                indegree[u] += 1
            else:
                return -1

        roots = [i for i in range(n) if indegree[i] == 0]

        if len(roots) != 1:
            return -1

        root = roots[0]

        if len(adj[root]) > 2:
            return -1

        if any(indegree[i] != 1 for i in range(n) if i != root):
            return -1

        return root