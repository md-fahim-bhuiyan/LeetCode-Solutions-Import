class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        r = int(str(n)[::-1])
        a, b = min(n, r), max(n, r)
        if b < 2: return 0
        s = [1] * (b + 1)
        s[0] = s[1] = 0
        for i in range(2, int(b**0.5) + 1):
            if s[i]:
                for j in range(i * i, b + 1, i):
                    s[j] = 0
        res = 0
        for i in range(a, b + 1):
            if s[i]:
                res += i
        return res