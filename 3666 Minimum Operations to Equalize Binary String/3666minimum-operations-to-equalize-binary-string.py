class Solution:
    def minOperations(self, s: str, k: int) -> int:
        n = len(s)
        z = s.count('0')
        neg_inf = -sys.maxsize
        pos_inf = sys.maxsize

        if z == 0:
            return 0
        if k % 2 == 0 and z % 2 == 1:
            return -1

        m = (z + k - 1) // k
        for c in range(m, n + 1):
            t = c * k
            if (t & 1) != (z & 1):
                continue
            mx = n * c - z if c % 2 == 0 else n * c - (n - z)
            if t <= mx:
                return c
        return -1
        