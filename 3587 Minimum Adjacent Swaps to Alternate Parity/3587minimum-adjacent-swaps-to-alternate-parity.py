from typing import List

class Solution:
    def minSwaps(self, a: List[int]) -> int:
        e, o = [i for i, x in enumerate(a) if x % 2 == 0], [i for i, x in enumerate(a) if x % 2]
        ne, no = len(e), len(o)
        if abs(ne - no) > 1: return -1
        def f(idx, s): return sum(abs(p - (s + 2*i)) for i, p in enumerate(idx))
        if ne > no: return f(e, 0)
        if no > ne: return f(o, 0)
        return min(f(e, 0), f(o, 0))