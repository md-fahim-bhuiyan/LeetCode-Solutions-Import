class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        o = s.count('1')
        c3 = o + 2 - 2 * ((s[0] == '1') + (s[-1] == '1')) if n >= 2 else float('inf')
        return min(n - o, max(0, o - 1), c3)