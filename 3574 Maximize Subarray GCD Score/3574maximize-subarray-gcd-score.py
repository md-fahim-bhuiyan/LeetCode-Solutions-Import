from typing import List
import math

class Solution:
    def maxGCDScore(self, nums: List[int], k: int) -> int:
        def pow2(x):
            return (x & -x).bit_length() - 1

        n = len(nums)
        ans = 0

        for i in range(n):
            g = 0
            min_p2 = 10**9
            count_min = 0

            for j in range(i, n):
                x = nums[j]

                g = math.gcd(g, x)

                p2 = pow2(x)

                if p2 < min_p2:
                    min_p2 = p2
                    count_min = 1
                elif p2 == min_p2:
                    count_min += 1

                length = j - i + 1

                base = g * length
                ans = max(ans, base)

                # only meaningful condition
                if count_min <= k:
                    ans = max(ans, g * 2 * length)

        return ans