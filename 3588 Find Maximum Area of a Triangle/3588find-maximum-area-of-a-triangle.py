import collections as c
from typing import List
class Solution:
    def maxArea(self, a: List[List[int]]) -> int:
        n = len(a); x, y = c.defaultdict(list), c.defaultdict(list); r = 0
        if n < 3: return -1
        for i, j in a: x[i].append(j); y[j].append(i)
        for d in [x, y]:
            if len(d) > 1: mn, mx = min(d), max(d)
            else: continue
            for k, v in d.items():
                if len(v) >= 2: b = max(v) - min(v); h = max(k - mn, mx - k); r = max(r, b * h) if h else r
        return r if r else -1