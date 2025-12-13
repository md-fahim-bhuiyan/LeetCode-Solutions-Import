import heapq

class Solution:
    def minCostConnectPoints(self, points):
        n = len(points)
        visited = [False] * n
        minHeap = [(0, 0)]  # (cost, point_index)
        res = 0
        edges_used = 0
        
        while edges_used < n:
            cost, u = heapq.heappop(minHeap)
            if visited[u]:
                continue
            visited[u] = True
            res += cost
            edges_used += 1
            for v in range(n):
                if not visited[v]:
                    dist = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1])
                    heapq.heappush(minHeap, (dist, v))
        
        return res
