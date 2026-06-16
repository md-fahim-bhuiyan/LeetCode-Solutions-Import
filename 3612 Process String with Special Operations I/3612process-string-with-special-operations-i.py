class Solution:
    def processStr(self, s: str) -> str:
        r = ""
        for c in s:
            if 'a' <= c <= 'z':
                r += c
            elif c == '*':
                r = r[:-1]
            elif c == '#':
                r += r
            else: r = r[::-1]
        return r