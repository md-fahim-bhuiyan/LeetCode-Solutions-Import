from typing import List
from collections import defaultdict

class Solution:
    def getLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1

        for left in range(n):
            count = defaultdict(int)
            freq_count = defaultdict(int) 

            for right in range(left, n):
                x = nums[right]

                old = count[x]
                if old > 0:
                    freq_count[old] -= 1
                    if freq_count[old] == 0:
                        del freq_count[old]

                count[x] = old + 1
                freq_count[old + 1] += 1

                length = right - left + 1

                if len(count) == 1:
                    ans = max(ans, length)

                elif len(freq_count) == 2:
                    f1, f2 = sorted(freq_count.keys())
                    if f2 == 2 * f1:
                        ans = max(ans, length)

        return ans