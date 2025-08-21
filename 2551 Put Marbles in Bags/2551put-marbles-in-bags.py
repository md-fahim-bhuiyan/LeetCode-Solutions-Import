from typing import List

class Solution:
    def putMarbles(self, weights: List[int], k: int) -> int:
        if k == 1: 
            return 0
        pair = [a + b for a, b in zip(weights, weights[1:])]
        pair.sort()
        return sum(pair[-(k-1):]) - sum(pair[:k-1])
