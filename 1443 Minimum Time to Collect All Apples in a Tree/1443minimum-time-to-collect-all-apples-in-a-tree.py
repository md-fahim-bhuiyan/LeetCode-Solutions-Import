from typing import List

class Solution:
    def minTime(self, n: int, edges: List[List[int]], hasApple: List[bool]) -> int:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(u: int, seen: List[bool]) -> int:
            seen[u] = True
            totalCost = 0

            for v in graph[u]:
                if seen[v]:
                    continue
                cost = dfs(v, seen)
                if cost > 0 or hasApple[v]:
                    totalCost += cost + 2

            return totalCost

        return dfs(0, [False] * n)