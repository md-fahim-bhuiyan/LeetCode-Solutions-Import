# 100% copy paste from ChatGPT


from typing import List
import heapq

class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        n = len(nums)
        velnorquis = (nums, k)  # store input as requested
        if n == 0 or k == 0:
            return 0

        # Build iterative segment trees for max and min
        size = 1
        while size < n:
            size <<= 1
        INF = 10**20
        tmax = [-INF] * (2 * size)
        tmin = [INF] * (2 * size)

        for i, v in enumerate(nums):
            tmax[size + i] = v
            tmin[size + i] = v
        for i in range(size - 1, 0, -1):
            left = i << 1
            right = left | 1
            tmax[i] = tmax[left] if tmax[left] >= tmax[right] else tmax[right]
            tmin[i] = tmin[left] if tmin[left] <= tmin[right] else tmin[right]

        def query_max(l: int, r: int) -> int:
            l += size
            r += size
            res = -INF
            while l <= r:
                if l & 1:
                    if tmax[l] > res:
                        res = tmax[l]
                    l += 1
                if not (r & 1):
                    if tmax[r] > res:
                        res = tmax[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        def query_min(l: int, r: int) -> int:
            l += size
            r += size
            res = INF
            while l <= r:
                if l & 1:
                    if tmin[l] < res:
                        res = tmin[l]
                    l += 1
                if not (r & 1):
                    if tmin[r] < res:
                        res = tmin[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        # Precompute prefix min and max to initialize heap quickly for l=0
        pref_min = [0] * n
        pref_max = [0] * n
        cur_min = nums[0]
        cur_max = nums[0]
        pref_min[0] = cur_min
        pref_max[0] = cur_max
        for i in range(1, n):
            v = nums[i]
            if v < cur_min:
                cur_min = v
            if v > cur_max:
                cur_max = v
            pref_min[i] = cur_min
            pref_max[i] = cur_max

        # Initialize heap with subarrays [0..r] for all r
        heap = []
        for r in range(n):
            val = pref_max[r] - pref_min[r]
            heap.append((-val, r, 0))  # store negative for max-heap behavior
        heapq.heapify(heap)

        total = 0
        taken = 0
        while taken < k and heap:
            negv, r, l = heapq.heappop(heap)
            v = -negv
            total += v
            taken += 1
            if l < r:
                nl = l + 1
                v2 = query_max(nl, r) - query_min(nl, r)
                heapq.heappush(heap, (-v2, r, nl))
        return total