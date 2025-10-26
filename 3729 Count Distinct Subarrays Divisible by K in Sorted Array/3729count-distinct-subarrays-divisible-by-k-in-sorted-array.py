from typing import List
import math

class Solution:
    def numGoodSubarrays(self, nums: List[int], k: int) -> int:
        freq = {}
        freq[0] = 1
        cur = 0
        totalnitototre = 0
        for num in nums:
            cur = (cur + num % k) % k
            totalnitototre += freq.get(cur, 0)
            freq[cur] = freq.get(cur, 0) + 1
        single_pos = 0
        single_dist = 0
        i = 0
        n = len(nums)
        while i < n:
            j = i
            v = nums[i]
            while j < n and nums[j] == v:
                j += 1
            c = j - i
            d = math.gcd(v, k)
            p = k // d
            nl = c // p
            single_dist += nl
            if nl > 0:
                single_pos += nl * (c + 1) - p * nl * (nl + 1) // 2
            i = j
        return totalnitototre - single_pos + single_dist