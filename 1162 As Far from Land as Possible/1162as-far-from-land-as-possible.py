from collections import deque

class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        n = len(grid)
        queue = deque()
        
        # Add all land cells to the queue
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    queue.append((i, j))
        
        # If there's no land or no water, return -1
        if len(queue) == 0 or len(queue) == n * n:
            return -1
        
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        distance = -1
        
        # BFS
        while queue:
            distance += 1
            for _ in range(len(queue)):
                x, y = queue.popleft()
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 0:
                        grid[nx][ny] = 1  # mark as visited
                        queue.append((nx, ny))
        
        return distance
