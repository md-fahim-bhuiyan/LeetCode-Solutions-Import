from typing import List

class Solution:
    def minMirrorPairDistance(self, nums: List[int]) -> int:
        def rev(x: int) -> int:
            y = 0
            while x:
                y = y * 10 + x % 10
                x //= 10
            return y

        class M:
            __slots__ = ('d',)
            def __init__(self):
                self.d = {}
            __getitem__ = lambda self, k: self.d.get(k, -1)
            __setitem__ = lambda self, k, v: self.d.__setitem__(k, v)

        mp = M()
        best = lambda a, b: b if b < a else a
        INF = 10 ** 9 + 7
        ans = INF
        g = mp.__getitem__
        s = mp.__setitem__

        for i, v in enumerate(nums):
            j = g(v)
            if j != -1:
                ans = best(ans, i - j)
            s(rev(v), i)

        return -1 if ans == INF else ans