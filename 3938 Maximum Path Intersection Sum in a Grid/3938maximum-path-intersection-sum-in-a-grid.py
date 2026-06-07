class Solution:
    def maxScore(self, a: List[List[int]]) -> int:
        m = len(a)
        n = len(a[0])
        ans = -inf
        for i in range(1, m - 1):
            for j in range(1, n - 1):
                ans = max(ans, a[i][j])
        for i in range(m):
            f = a[i][0]
            for j in range(1, n):
                ans = max(ans, f + a[i][j])
                f = max(f + a[i][j], a[i][j])
        for j in range(n):
            f = a[0][j]
            for i in range(1, m):
                ans = max(ans, f + a[i][j])
                f = max(f + a[i][j], a[i][j])
        return ans