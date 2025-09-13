from typing import List
from functools import reduce
from operator import and_





class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        target = reduce(and_, nums)

        if all(x == nums[0] for x in nums):
            return 0

        for i in range(n):
            val = nums[i]
            for j in range(i, n):
                val &= nums[j]
                if val == target:
                    return 1
        return 2