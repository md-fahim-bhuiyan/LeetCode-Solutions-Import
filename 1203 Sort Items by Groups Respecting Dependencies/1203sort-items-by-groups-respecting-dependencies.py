from collections import defaultdict

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        graph = [[] for _ in range(n + m)]
        inDegrees = [0] * (n + m)

        # Map each group's node to an imaginary node n + group_id
        for i in range(n):
            if group[i] == -1:
                continue
            graph[n + group[i]].append(i)
            inDegrees[i] += 1

        for i in range(n):
            for b in beforeItems[i]:
                u = b if group[b] == -1 else n + group[b]
                v = i if group[i] == -1 else n + group[i]
                if u == v:
                    graph[b].append(i)
                    inDegrees[i] += 1
                else:
                    graph[u].append(v)
                    inDegrees[v] += 1

        ans = []

        def dfs(u):
            if u < n:
                ans.append(u)
            inDegrees[u] = -1  # mark visited
            for v in graph[u]:
                inDegrees[v] -= 1
                if inDegrees[v] == 0:
                    dfs(v)

        for i in range(n + m):
            if inDegrees[i] == 0:
                dfs(i)

        return ans if len(ans) == n else []
