from bisect import bisect_left
import math

class Solution:
    def successfulPairs(self, spells, potions, success):
        potions.sort()
        n = len(potions)
        res = []

        for spell in spells:
            # minimum potion strength needed
            min_potion = (success + spell - 1) // spell  # ceil(success / spell)
            # find first index where potion >= min_potion
            idx = bisect_left(potions, min_potion)
            res.append(n - idx)
        
        return res
