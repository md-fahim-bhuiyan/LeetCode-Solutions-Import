import heapq
from collections import defaultdict

class Solution:
    def minimumWeight(self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int) -> int:
        def dijkstra(start, graph):
            dist = [float('inf')] * n
            dist[start] = 0
            heap = [(0, start)]
            while heap:
                d, u = heapq.heappop(heap)
                if d > dist[u]:
                    continue
                for v, w in graph[u]:
                    if dist[v] > d + w:
                        dist[v] = d + w
                        heapq.heappush(heap, (dist[v], v))
            return dist
        
        # Build graph and reversed graph
        graph = [[] for _ in range(n)]
        rev_graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            rev_graph[v].append((u, w))  # reverse edge for dest->node
        
        dist1 = dijkstra(src1, graph)
        dist2 = dijkstra(src2, graph)
        dist3 = dijkstra(dest, rev_graph)
        
        ans = float('inf')
        for i in range(n):
            if dist1[i] != float('inf') and dist2[i] != float('inf') and dist3[i] != float('inf'):
                ans = min(ans, dist1[i] + dist2[i] + dist3[i])
        
        return -1 if ans == float('inf') else ans
