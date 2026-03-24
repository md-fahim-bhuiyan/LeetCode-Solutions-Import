from typing import List

class Solution:
    def minRemovals(self, nums: List[int], target: int) -> int:
        M = 1 << 14
        dp = [-1] * M
        dp[0] = 0

        for x in nums:
            ndp = dp[:]
            for v in range(M):
                if dp[v] != -1:
                    nv = v ^ x
                    if dp[v] + 1 > ndp[nv]:
                        ndp[nv] = dp[v] + 1
            dp = ndp

        if dp[target] == -1:
            return -1
        return len(nums) - dp[target]