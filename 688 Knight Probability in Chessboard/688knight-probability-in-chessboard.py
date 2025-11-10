class Solution:
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        directions = [
            (2, 1), (2, -1), (-2, 1), (-2, -1),
            (1, 2), (1, -2), (-1, 2), (-1, -2)
        ]

        dp = [[0] * n for _ in range(n)]
        dp[row][column] = 1.0

        for _ in range(k):
            next_dp = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    if dp[i][j] > 0:
                        for dx, dy in directions:
                            x, y = i + dx, j + dy
                            if 0 <= x < n and 0 <= y < n:
                                next_dp[x][y] += dp[i][j] / 8.0
            dp = next_dp

        return sum(map(sum, dp))
