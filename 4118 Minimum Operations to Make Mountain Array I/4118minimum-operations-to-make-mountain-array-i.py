import numpy as np
from typing import List

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        V = max(nums) + n + 5
        INF = 10**9
        v = np.arange(V + 1, dtype=np.int64)

        def run(seq):
            cur = np.abs(seq[0] - v)
            cur[0] = INF
            out = [cur]
            for x in seq[1:]:
                pm = np.minimum.accumulate(cur)
                new = np.full(V + 1, INF, dtype=np.int64)
                new[1:] = pm[:-1] + np.abs(x - v[1:])
                cur = np.minimum(new, INF)
                out.append(cur)
            return out

        L = run(nums)
        R = run(nums[::-1])[::-1]

        best = INF
        for p in range(1, n - 1):
            tot = L[p] + R[p] - np.abs(nums[p] - v)
            best = min(best, int(tot[1:].min()))
        return best if best < INF else -1