from typing import List
import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def qs(l, r, k):
            pivot = nums[random.randint(l, r)]
            i, j, m = l, l, r
            while j <= m:
                if nums[j] > pivot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
                    j += 1
                elif nums[j] < pivot:
                    nums[j], nums[m] = nums[m], nums[j]
                    m -= 1
                else:
                    j += 1
            if k-1 < i:
                return qs(l, i-1, k)
            elif k-1 > m:
                return qs(m+1, r, k)
            else:
                return pivot
        return qs(0, len(nums)-1, k)
