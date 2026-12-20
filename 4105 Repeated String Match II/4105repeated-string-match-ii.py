class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        n, m = len(a), len(b)
        L, N = m * y, n * x
        if L > N:
            return False

        p, q = n, m
        while q:
            p, q = q, p % q
        k = n * m // p
        limit = min(L, k)

        for start in range(min(n - 1, N - L) + 1):
            for j in range(limit):
                if a[(start + j) % n] != b[j % m]:
                    break
            else:
                return True
        return False