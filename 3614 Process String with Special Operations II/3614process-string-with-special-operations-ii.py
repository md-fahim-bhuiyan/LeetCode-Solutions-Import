class Solution:
    def processStr(self, s: str, k: int) -> str:
        n = len(s)
        l = [0] * (n + 1)
        for i, c in enumerate(s):
            if c == '*':
                l[i + 1] = max(l[i] - 1, 0)
            elif c == '#':
                l[i + 1] = l[i] * 2
            elif c == '%':
                l[i + 1] = l[i]
            else :
                l[i + 1] = l[i] + 1
        if k < 0 or k >= l[n]:
            return '.'

        x = k
        for i in range(n, 0, -1):
            c = s[i - 1]
            p = l[i - 1]
            if c == '#':
                if x >= p:
                    x -= p
            elif c == '%':
                x = p - 1 - x
            elif c == '*':
                continue
            else:
                if x == p:
                    return c
        return '.'