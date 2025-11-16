class Solution:
    def numSub(self, s: str) -> int:
        mod = 10**9 + 7
        res = cur = 0
        for c in s:
            if c == '1':
                cur += 1
                res += cur
            else:
                cur = 0
        return res % mod
