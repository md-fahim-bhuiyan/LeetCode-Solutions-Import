from itertools import groupby
from math import gcd
class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        CT = 1
        for R, G in groupby(v % k for v in nums):
            M = sum(1 for _ in G)
            D = k // gcd(R, k)
            CT = max(CT, (M - 1) // D * D + 1)
        return CT