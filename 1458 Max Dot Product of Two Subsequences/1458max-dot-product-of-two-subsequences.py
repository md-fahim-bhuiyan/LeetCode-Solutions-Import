from typing import List

class Solution:
    def maxDotProduct(self, nums1: List[int], nums2: List[int]) -> int:
        m, n = len(nums1), len(nums2)

        NEG = float("-inf")
        dp = [[NEG] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                prod = nums1[i - 1] * nums2[j - 1]

                dp[i][j] = max(
                    dp[i - 1][j],                      # Skip nums1[i-1]
                    dp[i][j - 1],                      # Skip nums2[j-1]
                    prod,                              # Start new subsequence
                    prod + max(0, dp[i - 1][j - 1])   # Extend previous
                )

        return dp[m][n]