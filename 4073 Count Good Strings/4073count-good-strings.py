class Solution:
    def countGoodStrings(self, n: int) -> int:
        M = 10 ** 9 + 7
        a, b = 0, 1
        for bit in bin(n)[2:]:
            a, b = a * (2 * b - a) % M, (a * a + b * b) % M
            if bit == '1':
                a, b = b, (a + b) % M
        return 2 * a % M