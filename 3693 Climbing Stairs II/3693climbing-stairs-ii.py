from typing import List
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            min_cost = float('inf')
            for k in range(1, min(4, i + 1)):
                jump_cost = costs[i - 1] + k * k
                min_cost = min(min_cost, dp[i - k] + jump_cost)
            dp[i] = min_cost
        return dp[n]