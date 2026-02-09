from collections import deque

class Solution:
    def findShortestCycle(self, n: int, edges: list[list[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        min_cycle = float('inf')
        
        for i in range(n):
            # dist stores distance from start node i
            dist = [-1] * n
            dist[i] = 0
            queue = deque([i])
            
            # parent array to avoid going back to the immediate source
            parent = [-1] * n
            
            while queue:
                u = queue.popleft()
                
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        queue.append(v)
                    elif v != parent[u]:
                        # Cycle detected
                        min_cycle = min(min_cycle, dist[u] + dist[v] + 1)
                        # Optimization: since BFS finds shortest paths, 
                        # any other cycle from this start node won't be shorter.
                        if min_cycle == 3: return 3 
            
        return min_cycle if min_cycle != float('inf') else -1