class PrimeHop:
    __slots__ = ("isp", "nxt")

    def __init__(self, n: int):
        a = bytearray(b"\x01") * (n + 1)
        a[:2] = b"\x00\x00"
        r = int(n ** 0.5)
        for p in range(2, r + 1):
            if a[p]:
                s = p * p
                if s <= n:
                    a[s : n + 1 : p] = b"\x00" * (((n - s) // p) + 1)
        nxt = [-1] * (n + 2)
        cur = -1
        for i in range(n, -1, -1):
            if a[i]:
                cur = i
            nxt[i] = cur
        self.isp, self.nxt = a, nxt


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        mx = max(nums) + 200000
        tb = PrimeHop(mx)
        isp, nxt = tb.isp, tb.nxt

        f_odd = lambda x: 0 if not isp[x] else (2 if x == 2 else 1)
        f_even = lambda x: nxt[x] - x

        ans = 0
        for i, x in enumerate(nums):
            ans += f_even(x) if (i & 1) == 0 else f_odd(x)
        return ans