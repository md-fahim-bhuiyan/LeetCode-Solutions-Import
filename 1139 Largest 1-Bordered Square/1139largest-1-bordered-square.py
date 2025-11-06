class Solution:
    def largest1BorderedSquare(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        m, n = len(grid), len(grid[0])
        # dp_right[i][j]: number of consecutive 1s to the right starting from (i,j)
        # dp_down[i][j]: number of consecutive 1s downward starting from (i,j)
        dp_right = [[0] * n for _ in range(m)]
        dp_down = [[0] * n for _ in range(m)]
        
        for i in reversed(range(m)):
            for j in reversed(range(n)):
                if grid[i][j] == 1:
                    dp_right[i][j] = 1 + (dp_right[i][j+1] if j + 1 < n else 0)
                    dp_down[i][j] = 1 + (dp_down[i+1][j] if i + 1 < m else 0)
        
        max_side = 0
        for i in range(m):
            for j in range(n):
                small = min(dp_right[i][j], dp_down[i][j])
                while small > max_side:
                    # check bottom and right borders
                    if dp_down[i][j + small - 1] >= small and dp_right[i + small - 1][j] >= small:
                        max_side = small
                        break
                    small -= 1
        
        return max_side * max_side
