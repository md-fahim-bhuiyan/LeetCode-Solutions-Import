from typing import List
from functools import lru_cache

class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        total = sum(nums)
        if total % k != 0:
            return False
        target = total // k
        nums.sort(reverse=True)  # helps prune faster

        @lru_cache(maxsize=None)
        def dfs(mask, curr_sum):
            if mask == 0:
                return True
            for i in range(n):
                if mask & (1 << i):
                    if nums[i] + curr_sum > target:
                        continue
                    next_sum = (curr_sum + nums[i]) % target
                    if dfs(mask ^ (1 << i), next_sum):
                        return True
            return False

        full_mask = (1 << n) - 1
        return dfs(full_mask, 0)
