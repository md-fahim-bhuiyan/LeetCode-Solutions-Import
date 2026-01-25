from typing import List

class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        idx = []
        vals = []

        for i, v in enumerate(nums):
            if v >= 0:
                idx.append(i)
                vals.append(v)
        m = len(vals)
        if m == 0:
            return nums
        k %= m
        vals = vals[k:] + vals[:k]
        for i, v in zip(idx, vals):
            nums[i] = v
        return nums