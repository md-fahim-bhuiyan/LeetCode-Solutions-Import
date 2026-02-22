from collections import defaultdict
from fractions import Fraction

class Solution:
    def countSequences(self, nums: List[int], k: int) -> int:
        dp = {Fraction(1): 1}
        
        for x in nums:
            next_dp = defaultdict(int)
            for val, count in dp.items():
                next_dp[val * x] += count
                next_dp[val / x] += count
                next_dp[val] += count
            dp = next_dp
            
        return dp.get(Fraction(k), 0)