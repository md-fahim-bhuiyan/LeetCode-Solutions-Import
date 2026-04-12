from functools import reduce

class _Cnt:
    __slots__ = ("d",)
    def __init__(self, d: int):
        self.d = d
    def __call__(self, x: int) -> int:
        d = self.d
        c = 0
        while x:
            x, r = divmod(x, 10)
            c += (r == d)
        return c

class _Agg:
    __slots__ = ("v",)
    def __init__(self):
        self.v = 0
    def push(self, x: int):
        self.v += x
        return self
    def get(self) -> int:
        return self.v

class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        f = _Cnt(digit)
        a = _Agg()
        reduce(lambda acc, y: acc.push(f(y)), nums, a)
        return a.get()