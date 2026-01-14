import functools
import math

class Solution:
    def getMaxGridHappiness(self, m: int, n: int, introvertsCount: int, extrovertsCount: int) -> int:
        def getPlacementCost(i: int, j: int, inMask: int, exMask: int, diff: int) -> int:
            cost = 0
            if i > 0:
                if (1 << (n - 1)) & inMask:
                    cost += diff - 30
                if (1 << (n - 1)) & exMask:
                    cost += diff + 20
            if j > 0:
                if 1 & inMask:
                    cost += diff - 30
                if 1 & exMask:
                    cost += diff + 20
            return cost

        @functools.lru_cache(None)
        def dp(pos: int, inMask: int, exMask: int, inCount: int, exCount: int) -> int:
            i, j = divmod(pos, n)
            if i == m:
                return 0

            shiftedInMask = (inMask << 1) & ((1 << n) - 1)
            shiftedExMask = (exMask << 1) & ((1 << n) - 1)

            skip = dp(pos + 1, shiftedInMask, shiftedExMask, inCount, exCount)
            
            placeIntrovert = (
                120 + getPlacementCost(i, j, inMask, exMask, -30) +
                dp(pos + 1, shiftedInMask + 1, shiftedExMask, inCount - 1, exCount)
                if inCount > 0
                else -math.inf)
            
            placeExtrovert = (
                40 + getPlacementCost(i, j, inMask, exMask, 20) +
                dp(pos + 1, shiftedInMask, shiftedExMask + 1, inCount, exCount - 1)
                if exCount > 0
                else -math.inf)
            
            return max(skip, placeIntrovert, placeExtrovert)

        return dp(0, 0, 0, introvertsCount, extrovertsCount)