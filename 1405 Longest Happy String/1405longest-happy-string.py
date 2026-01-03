class Solution:
    def longestDiverseString(self, a, b, c, A='a', B='b', C='c'):
        if a < b:
            return self.longestDiverseString(b, a, c, B, A, C)
        if b < c:
            return self.longestDiverseString(a, c, b, A, C, B)
        if b == 0:
            return A * min(a, 2)

        useA = min(a, 2)
        useB = 1 if a - useA >= b else 0

        return (
            A * useA
            + B * useB
            + self.longestDiverseString(a - useA, b - useB, c, A, B, C)
        )
