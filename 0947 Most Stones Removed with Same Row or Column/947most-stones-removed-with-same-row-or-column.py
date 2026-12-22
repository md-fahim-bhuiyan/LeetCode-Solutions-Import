from collections import defaultdict

class Solution:
    def removeStones(self, stones):
        n = len(stones)
        visited = [False] * n

        def dfs(i):
            visited[i] = True
            x1, y1 = stones[i]
            for j in range(n):
                if not visited[j]:
                    x2, y2 = stones[j]
                    if x1 == x2 or y1 == y2:
                        dfs(j)

        components = 0
        for i in range(n):
            if not visited[i]:
                dfs(i)
                components += 1

        return n - components
