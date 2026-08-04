from bisect import bisect_left
from collections import defaultdict

class Fenwick:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, i, v):
        while i <= self.n:
            self.bit[i] += v
            i += i & -i

    def sum(self, i):
        s = 0
        while i:
            s += self.bit[i]
            i -= i & -i
        return s


class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        odd = 0
        vals = [0]
        pref = [0]

        for x in nums:
            if x & 1:
                odd += 1
            pref.append(odd)
            vals.append(b * (len(pref) - 1 - odd) - a * odd)

        comp = sorted(set(vals))
        fw = Fenwick(len(comp))

        pending = defaultdict(list)
        pending[0].append(vals[0])

        ans = 0
        prev_odd = 0

        for i in range(1, len(pref)):
            if pref[i] > prev_odd:
                for v in pending[prev_odd]:
                    idx = bisect_left(comp, v) + 1
                    fw.add(idx, 1)
                prev_odd = pref[i]

            idx = bisect_left(comp, vals[i]) + 1
            ans += fw.sum(len(comp)) - fw.sum(idx - 1)
            pending[pref[i]].append(vals[i])

        return ans