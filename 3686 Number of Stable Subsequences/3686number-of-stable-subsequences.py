from typing import List

class Solution:
    def countStableSubsequences(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        odd1 = odd2 = even1 = even2 = 0

        for x in nums:
            a, b, c, d = odd1, odd2, even1, even2 
            if x & 1:  
                odd1  = (a + c + d + 1) % MOD
                odd2  = (b + a) % MOD
                even1, even2 = c, d
            else:      
                even1 = (c + a + b + 1) % MOD
                even2 = (d + c) % MOD
                odd1, odd2 = a, b

        return (odd1 + odd2 + even1 + even2) % MOD