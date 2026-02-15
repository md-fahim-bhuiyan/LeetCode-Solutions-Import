import collections

class Solution:
    def canReachCorner(self, xCorner: int, yCorner: int, circles: List[List[int]]) -> bool:
        def is_inside(x, y, circle):
            cx, cy, r = circle
            return (x - cx)**2 + (y - cy)**2 <= r**2

        n = len(circles)
        adj = [[] for _ in range(n)]
        
        # 1. Quick check: Does any circle cover the start or end?
        for c in circles:
            if is_inside(0, 0, c) or is_inside(xCorner, yCorner, c):
                return False

        # 2. Build Graph
        for i in range(n):
            xi, yi, ri = circles[i]
            for j in range(i + 1, n):
                xj, yj, rj = circles[j]
                dist_sq = (xi - xj)**2 + (yi - yj)**2
                # Standard circle overlap check
                if dist_sq <= (ri + rj)**2:
                    # Crucial Step: The intersection must be "relevant" to the rectangle
                    # For LeetCode 2910, we check if the overlap happens within bounds
                    if xi * rj + xj * ri < (ri + rj) * xCorner and \
                       yi * rj + yj * ri < (ri + rj) * yCorner:
                        adj[i].append(j)
                        adj[j].append(i)

        # 3. BFS Setup
        visited = [False] * n
        queue = collections.deque()
        is_sink = [False] * n
        
        for i in range(n):
            x, y, r = circles[i]
            
            # Source: Touches Left (x=0) or Top (y=yCorner)
            if (abs(x) <= r and 0 <= y <= yCorner) or \
               (abs(y - yCorner) <= r and 0 <= x <= xCorner):
                queue.append(i)
                visited[i] = True
            
            # Sink: Touches Right (x=xCorner) or Bottom (y=0)
            if (abs(x - xCorner) <= r and 0 <= y <= yCorner) or \
               (abs(y) <= r and 0 <= x <= xCorner):
                is_sink[i] = True
        
        # 4. Search for blocking path
        while queue:
            curr = queue.popleft()
            if is_sink[curr]:
                return False
            for neighbor in adj[curr]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
                    
        return True