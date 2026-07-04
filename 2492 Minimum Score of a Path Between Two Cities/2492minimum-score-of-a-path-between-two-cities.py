from collections import defaultdict, deque

class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        adj = defaultdict(list)
        for u, v, w in roads:
            adj[u].append((v, w))
            adj[v].append((u, w))
        
        visited = [False] * (n + 1)
        min_score = float('inf')
        queue = deque([1])
        visited[1] = True
        
        while queue:
            node = queue.popleft()
            for nei, w in adj[node]:
                min_score = min(min_score, w)
                if not visited[nei]:
                    visited[nei] = True
                    queue.append(nei)
        
        return min_score
