#copy paste

from typing import List
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Count frequencies
        freq_map = defaultdict(int)
        for num in nums:
            freq_map[num] += 1

        # Step 2: Create buckets where index is frequency
        n = len(nums)
        buckets = [[] for _ in range(n + 1)]
        for num, freq in freq_map.items():
            buckets[freq].append(num)

        # Step 3: Gather top k frequent elements
        res = []
        for i in range(n, 0, -1):  # start from high frequency
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
