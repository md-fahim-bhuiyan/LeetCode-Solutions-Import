from typing import List
from collections import Counter

class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        freq = Counter(nums)
        dom, total = max(freq.items(), key=lambda x: x[1])
        left_count, n = 0, len(nums)
        for i, v in enumerate(nums[:-1]):
            if v == dom:
                left_count += 1
            if 2 * left_count > (i+1) and 2 * (total - left_count) > (n - i - 1):
                return i
        return -1
