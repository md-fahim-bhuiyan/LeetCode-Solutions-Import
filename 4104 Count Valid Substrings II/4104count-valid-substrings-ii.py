class Solution:
    def countValidSubstrings(self, s: str) -> int:
        a = ab = abc = -1
        ans = 0
        for i, c in enumerate(s):
            if c == 'a':
                a = i
            elif c == 'b':
                if a != -1:
                    ab = a
            elif ab != -1:
                abc = max(abc, ab)
            ans += i - abc
        return ans