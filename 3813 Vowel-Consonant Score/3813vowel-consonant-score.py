class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        a, b = 0, 0
        ref = {'a', 'e', 'i', 'o', 'u'}
        for x in s:
            if 'a' <= x <= 'z':
                if x in ref:
                    a += 1
                else:
                    b += 1
        return a // b if b else 0