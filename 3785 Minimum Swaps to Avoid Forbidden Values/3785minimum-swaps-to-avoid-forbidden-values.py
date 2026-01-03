from collections import Counter
from typing import List

class Solution:
    def minSwaps(self, nums: List[int], forbidden: List[int]) -> int:
        n = len(nums)
        nums_counts = Counter(nums)
        forb_counts = Counter(forbidden)
        
        distinct_nums = set(nums) | set(forbidden)
        for num in distinct_nums:
            if nums_counts[num] + forb_counts[num] > n:
                return -1
        
        bad_indices_count = 0
        bad_values_counts = Counter()
        
        for i in range(n):
            if nums[i] == forbidden[i]:
                bad_indices_count += 1
                bad_values_counts[nums[i]] += 1
        
        if bad_indices_count == 0:
            return 0
            
        max_bad_freq = max(bad_values_counts.values())
        return max(max_bad_freq, (bad_indices_count + 1) // 2)