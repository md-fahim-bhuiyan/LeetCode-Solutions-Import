class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        c = 10**9 + 7
        a = 26
        b = 25
        m = n // k
        t = n % k
        x = a * pow(b, m - 1, c) % c
        y = a * pow(b, m, c) % c
        z = pow(y, t, c) * pow(x, k - t, c) % c
        return z