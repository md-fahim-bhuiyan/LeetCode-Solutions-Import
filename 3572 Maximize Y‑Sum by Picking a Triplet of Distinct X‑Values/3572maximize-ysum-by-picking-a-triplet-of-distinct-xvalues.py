from typing import List
from collections import defaultdict

class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        best = {}

        # Step 1: keep max y for each x
        for xi, yi in zip(x, y):
            if xi in best:
                best[xi] = max(best[xi], yi)
            else:
                best[xi] = yi

        # Step 2: need at least 3 distinct x values
        if len(best) < 3:
            return -1

        # Step 3: take top 3 y values
        top3 = sorted(best.values(), reverse=True)[:3]

        return sum(top3)