class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        n, m = len(nums1), len(nums2)
        inf = float('inf')
        dp = [[[-inf] * (m + 1) for _ in range(n + 1)] for _ in range(k + 1)]
        for i in range(n + 1):
            for j in range(m + 1):
                dp[0][i][j] = 0
                
        for p in range(1, k + 1):
            for i in range(1, n + 1):
                for j in range(1, m + 1):
                    res = max(dp[p][i-1][j], dp[p][i][j-1])
                    if dp[p-1][i-1][j-1] != -inf:
                        current_match = (nums1[i-1] * nums2[j-1]) + dp[p-1][i-1][j-1]
                        res = max(res, current_match)
                    dp[p][i][j] = res
        return int(dp[k][n][m])