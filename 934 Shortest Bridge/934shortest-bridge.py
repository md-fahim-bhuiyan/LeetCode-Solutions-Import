from collections import deque

class Solution:
    def shortestBridge(self, grid):
        n = len(grid)
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        visited = [[0]*n for _ in range(n)]
        
        def dfs(i,j,points):
            visited[i][j] = 1
            points.append((i,j))
            for dx,dy in dirs:
                ni,nj = i+dx, j+dy
                if 0<=ni<n and 0<=nj<n and grid[ni][nj]==1 and not visited[ni][nj]:
                    dfs(ni,nj,points)
        
        points1 = []
        found = False
        for i in range(n):
            if found: break
            for j in range(n):
                if grid[i][j]==1:
                    dfs(i,j,points1)
                    found = True
                    break
        
        queue = deque(points1)
        steps = 0
        while queue:
            for _ in range(len(queue)):
                x,y = queue.popleft()
                for dx,dy in dirs:
                    nx,ny = x+dx, y+dy
                    if 0<=nx<n and 0<=ny<n and visited[nx][ny]==0:
                        if grid[nx][ny]==1:
                            return steps
                        visited[nx][ny]=1
                        queue.append((nx,ny))
            steps += 1
