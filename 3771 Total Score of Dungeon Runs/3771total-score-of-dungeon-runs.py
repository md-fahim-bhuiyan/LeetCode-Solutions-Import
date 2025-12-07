from typing import List
from bisect import bisect_left

class Solution:
    def totalScore(self, hp: int, damage: List[int], requirement: List[int]) -> int:
        n = len(damage)
        psum = [0] * (n + 1)
        for i in range(n):
            psum[i+1] = psum[i] + damage[i]
        
        total = 0
        for i in range(n):
            target = psum[i+1] - hp + requirement[i]
            idx = bisect_left(psum, target, 0, i + 1)
            if idx <= i:
                total += (i - idx + 1)
                
        return total