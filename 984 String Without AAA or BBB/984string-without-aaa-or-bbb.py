class Solution:
    def strWithout3a3b(self, A, B, a='a', b='b'):
        if A < B:
            return self.strWithout3a3b(B, A, b, a)
        if B == 0:
            return a * min(A, 2)
        useA = min(A, 2)
        useB = 1 if A - useA >= B else 0
        return a * useA + b * useB + self.strWithout3a3b(A - useA, B - useB, a, b)
