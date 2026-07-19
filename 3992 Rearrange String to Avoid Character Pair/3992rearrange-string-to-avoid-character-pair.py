class Solution(object):
    def rearrangeString(self, s, x, y):
        others = ''.join(c for c in s if c != x and c != y)
        return y * s.count(y) + others + x * s.count(x)