class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        n = len(grid)
        mem = [[[None] * n for _ in range(n)] for _ in range(n)]

        def dp(x1, y1, x2):
            y2 = x1 + y1 - x2
            if x1 >= n or y1 >= n or x2 >= n or y2 >= n:
                return -1
            if grid[x1][y1] == -1 or grid[x2][y2] == -1:
                return -1
            if x1 == n - 1 and y1 == n - 1:
                return grid[x1][y1]
            if mem[x1][y1][x2] is not None:
                return mem[x1][y1][x2]
            res = max(
                dp(x1 + 1, y1, x2),
                dp(x1, y1 + 1, x2),
                dp(x1 + 1, y1, x2 + 1),
                dp(x1, y1 + 1, x2 + 1)
            )
            if res == -1:
                mem[x1][y1][x2] = -1
                return -1
            res += grid[x1][y1]
            if x1 != x2:
                res += grid[x2][y2]
            mem[x1][y1][x2] = res
            return res

        return max(0, dp(0, 0, 0))
