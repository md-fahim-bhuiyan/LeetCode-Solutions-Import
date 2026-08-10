class Solution:
    def maxSquareArea(self, mat: list[list[int]]) -> int:
        m, n = len(mat), len(mat[0])
        dp = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if mat[i][j] == 1:
                    if i == 0 or j == 0:
                        dp[i][j] = 1
                    else:
                        dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
        def check(k: int) -> bool:
            min_r, max_r = float('inf'), float('-inf')
            min_c, max_c = float('inf'), float('-inf')
            count = 0
            for r in range(m - k + 1):
                for c in range(n - k + 1):
                    if dp[r + k - 1][c + k - 1] >= k:
                        count += 1
                        if r < min_r: min_r = r
                        if r > max_r: max_r = r
                        if c < min_c: min_c = c
                        if c > max_c: max_c = c
            if count < 2:
                return False
            return (max_r - min_r >= k) or (max_c - min_c >= k)
        low, high = 1, min(m, n)
        best_k = 0
        while low <= high:
            mid = (low + high) // 2
            if check(mid):
                best_k = mid
                low = mid + 1
            else:
                high = mid - 1    
        return best_k * best_k
    maximumArea = maxSquareArea
    maxArea = maxSquareArea