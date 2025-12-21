from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        s: set[int] = set()
        for i in reversed(nums):
            if i in s:
                break
            s.add(i)
            n -= 1
        return (n + 2) // 3