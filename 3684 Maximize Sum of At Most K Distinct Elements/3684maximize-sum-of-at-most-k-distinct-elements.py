from typing import List

class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        distinct_nums = list(set(nums))
        distinct_nums.sort(reverse=True)
        return distinct_nums[:k]