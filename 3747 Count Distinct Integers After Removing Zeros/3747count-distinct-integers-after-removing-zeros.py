class Solution:
    def countDistinct(self, n: int) -> int:
        s = str(n)
        L = len(s)
        t = sum(9**i for i in range(1, L))
        for i, c in enumerate(s):
            d = int(c)
            for x in range(1, d):
                t += 9**(L - i - 1)
            if d == 0:
                return t
        if '0' not in s:
            t += 1
        return t