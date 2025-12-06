class Solution:
    def matrixBlockSum(self, mat, k):
        m, n = len(mat), len(mat[0])

        # Build prefix sum matrix (1-indexed)
        pre = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pre[i+1][j+1] = (
                    mat[i][j]
                    + pre[i][j+1]
                    + pre[i+1][j]
                    - pre[i][j]
                )

        ans = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                r1 = max(0, i - k)
                c1 = max(0, j - k)
                r2 = min(m - 1, i + k)
                c2 = min(n - 1, j + k)

                # Convert to prefix sum indices (+1)
                ans[i][j] = (
                    pre[r2+1][c2+1]
                    - pre[r1][c2+1]
                    - pre[r2+1][c1]
                    + pre[r1][c1]
                )

        return ans
