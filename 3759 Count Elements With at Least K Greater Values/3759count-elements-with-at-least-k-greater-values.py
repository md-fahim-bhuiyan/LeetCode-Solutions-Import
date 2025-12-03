from typing import List

class Bag:
    __slots__ = ("v", "c")
    def __init__(self, a):
        d = {}
        for x in a:
            d[x] = d.get(x, 0) + 1
        self.v = sorted(d)
        self.c = [d[x] for x in self.v
        ]

    def cnt_ge(self, k):
        c = self.c
        s = 0
        r = 0
        for i in range(len(c) - 1, -1, -1):
            if s >= k:
                r += c[i]
            s += c[i]
        return r

class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        if not k:
            return len(nums)
        return Bag(nums).cnt_ge(k)