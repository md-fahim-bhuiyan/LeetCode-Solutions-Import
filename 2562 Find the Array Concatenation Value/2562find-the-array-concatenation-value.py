import math
from typing import List

class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        ans = 0
        i, j = 0, len(nums) - 1
        
        while i <= j:
            ans += nums[j]
            if i < j:
                ans += nums[i] * 10 ** (int(math.log10(nums[j])) + 1)
            i += 1
            j -= 1
        
        return ans