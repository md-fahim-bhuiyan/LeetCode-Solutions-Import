from typing import List

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)
        if s % 2: return False
        target = s // 2
        dp = set([0])
        for num in nums:
            new_dp = dp.copy()
            for t in dp:
                if t + num == target: return True
                if t + num < target: new_dp.add(t + num)
            dp = new_dp
        return target in dp
