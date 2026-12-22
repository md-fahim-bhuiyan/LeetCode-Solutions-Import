import heapq

class Solution:
    def swimInWater(self, grid):
        n = len(grid)
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        ans = grid[0][0]
        
        minHeap = [(grid[0][0], 0, 0)]  # (height, i, j)
        seen = [[False] * n for _ in range(n)]
        seen[0][0] = True

        while minHeap:
            height, i, j = heapq.heappop(minHeap)
            ans = max(ans, height)
            if i == n - 1 and j == n - 1:
                return ans

            for dx, dy in dirs:
                x, y = i + dx, j + dy
                if 0 <= x < n and 0 <= y < n and not seen[x][y]:
                    seen[x][y] = True
                    heapq.heappush(minHeap, (grid[x][y], x, y))

        return ans