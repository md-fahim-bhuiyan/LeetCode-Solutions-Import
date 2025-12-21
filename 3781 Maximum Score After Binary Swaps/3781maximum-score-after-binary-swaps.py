from heapq import heappop, heappush
from typing import List


class Solution:
    def maximumScore(self, nums: List[int], s: str) -> int:
        n = len(nums)
        ans = 0
        heap: list[int] = []
        for i in reversed(range(n)):
            heappush(heap, nums[i])
            ans += nums[i]
            if s[i] == "0":
                ans -= heappop(heap)
        return ans