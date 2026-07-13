from typing import List

class Solution:
    def minimumCost(self, nums: List[int], k: int) -> int:
        total_sum = sum(nums)
        M = max(0, (total_sum - 1) // k)
        total_cost = (M * (M + 1)) // 2
        return total_cost % (10**9 + 7)