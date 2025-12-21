from itertools import combinations
from typing import List


class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        nums.sort()
        nums.reverse()
        num: list[list[int]] = [[] for _ in range(3)]
        for n in nums:
            num[n % 3].append(n)
        nums.clear()
        for n in num:
            nums.extend(n[:3])
        ans = 0
        for i in combinations(nums, 3):
            if sum(i) % 3 == 0:
                ans = max(ans, sum(i))
        return ans