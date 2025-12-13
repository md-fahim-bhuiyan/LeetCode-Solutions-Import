class Graph:
    def __init__(self, n: int, edges: list[list[int]]):
        self.n = n
        self.dist = [[float('inf')] * n for _ in range(n)]
        for i in range(n):
            self.dist[i][i] = 0
        
        for u, v, w in edges:
            self.dist[u][v] = w
        
        # Floyd-Warshall
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if self.dist[i][k] != float('inf') and self.dist[k][j] != float('inf'):
                        self.dist[i][j] = min(self.dist[i][j], self.dist[i][k] + self.dist[k][j])
    
    def addEdge(self, edge: list[int]):
        u, v, w = edge
        if w >= self.dist[u][v]:
            return  # no shorter path introduced
        self.dist[u][v] = w
        n = self.n
        # Update affected distances
        for i in range(n):
            for j in range(n):
                if self.dist[i][u] != float('inf') and self.dist[v][j] != float('inf'):
                    self.dist[i][j] = min(self.dist[i][j], self.dist[i][u] + w + self.dist[v][j])
    
    def shortestPath(self, node1: int, node2: int) -> int:
        return self.dist[node1][node2] if self.dist[node1][node2] != float('inf') else -1
