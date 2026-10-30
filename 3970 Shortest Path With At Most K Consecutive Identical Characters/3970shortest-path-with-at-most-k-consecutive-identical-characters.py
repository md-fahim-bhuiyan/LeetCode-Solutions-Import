import heapq
from typing import List

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            
        # pq stores: (cost, node, consecutive_count)
        # Starting at node 0 with count 1
        pq = [(0, 0, 1)]
        
        # Visited or best cost dictionary mapping (node, count) -> min_cost
        best = {}
        
        while pq:
            cost, u, count = heapq.heappop(pq)
            
            if u == n - 1:
                return cost
                
            if best.get((u, count), float('inf')) < cost:
                continue
                
            for v, w in adj[u]:
                if labels[v] == labels[u]:
                    new_count = count + 1
                else:
                    new_count = 1
                    
                if new_count <= k:
                    next_cost = cost + w
                    if next_cost < best.get((v, new_count), float('inf')):
                        best[(v, new_count)] = next_cost
                        heapq.heappush(pq, (next_cost, v, new_count))
                        
        return -1