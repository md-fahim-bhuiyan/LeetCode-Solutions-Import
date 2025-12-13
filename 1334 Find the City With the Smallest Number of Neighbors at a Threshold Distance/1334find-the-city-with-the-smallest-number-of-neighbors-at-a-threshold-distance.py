class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        INF = float('inf')
        dist = [[INF]*n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
        
        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w
        
        # Floyd-Warshall
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
        
        result_city = -1
        min_neighbors = n + 1
        
        for i in range(n):
            count = sum(dist[i][j] <= distanceThreshold for j in range(n) if i != j)
            if count < min_neighbors or (count == min_neighbors and i > result_city):
                min_neighbors = count
                result_city = i
        
        return result_city
