class Solution:
    def tilingRectangle(self, n: int, m: int) -> int:
        # Initialize grid
        grid = [[0] * m for _ in range(n)]
        self.res = n * m  # Maximum possible tiles (all 1x1 squares)
        
        def dfs(count):
            # Prune if current count already >= best found
            if count >= self.res:
                return
            # Find the first empty cell
            for i in range(n):
                for j in range(m):
                    if grid[i][j] == 0:
                        # Try placing largest possible square at (i,j)
                        max_size = min(n - i, m - j)
                        for k in range(max_size, 0, -1):
                            # Check if we can place k x k square
                            if all(grid[i + x][j + y] == 0 for x in range(k) for y in range(k)):
                                # Place square
                                for x in range(k):
                                    for y in range(k):
                                        grid[i + x][j + y] = 1
                                dfs(count + 1)
                                # Remove square (backtrack)
                                for x in range(k):
                                    for y in range(k):
                                        grid[i + x][j + y] = 0
                        return
            # If no empty cell found, update result
            self.res = min(self.res, count)
        
        dfs(0)
        return self.res
