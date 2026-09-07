class Solution:
    def countRotations(self, s: str, k: int) -> int:
        n = len(s)
        equal = 0
        for i in range(n):
            if s[i] == s[(i + 1) % n]:
                equal += 1
        if k == equal - 1:
            return equal
        if k == equal:
            return n - equal
        return 0