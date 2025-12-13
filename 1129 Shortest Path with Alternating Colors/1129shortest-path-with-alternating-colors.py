from collections import deque, defaultdict

class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        # Build adjacency lists
        red_adj = defaultdict(list)
        blue_adj = defaultdict(list)
        for u, v in redEdges:
            red_adj[u].append(v)
        for u, v in blueEdges:
            blue_adj[u].append(v)
        
        res = [-1] * n
        queue = deque([(0, 0, None)])  # node, distance, last_color
        visited = set([(0, None)])
        
        while queue:
            node, dist, last_color = queue.popleft()
            if res[node] == -1:
                res[node] = dist
            
            # Explore next edges
            if last_color != "red":
                for nei in red_adj[node]:
                    if (nei, "red") not in visited:
                        visited.add((nei, "red"))
                        queue.append((nei, dist + 1, "red"))
            if last_color != "blue":
                for nei in blue_adj[node]:
                    if (nei, "blue") not in visited:
                        visited.add((nei, "blue"))
                        queue.append((nei, dist + 1, "blue"))
        
        return res
