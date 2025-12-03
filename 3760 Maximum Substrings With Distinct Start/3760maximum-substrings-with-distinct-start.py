idx = lambda c: ord(c) - 97

class Acc:
    __slots__ = ('m',)
    def __init__(self):
        self.m = 0
    def put(self, c):
        self.m |= 1 << idx(c)
    def ans(self):
        return self.m.bit_count()

def make_acc():
    return Acc()

def distinct_chars(s: str) -> int:
    a = make_acc()
    for ch in s:
        a.put(ch)
    return a.ans()

def proc_str(s: str, f):
    return f(s)

class Solution:
    def maxDistinct(self, s: str) -> int:
        return proc_str(s, distinct_chars)