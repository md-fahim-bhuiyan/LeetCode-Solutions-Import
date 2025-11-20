class Solution:
    def popcountDepth(self, n: int, k: int) -> int:
        L = n.bit_length()
        d = [0] * (L + 1)
        for i in range(2, L + 1):
            d[i] = d[i.bit_count()] + 1

        def f(t: int) -> int:
            r, ans = t, 0
            for i in range(L - 1, -1, -1):
                if n >> i & 1:
                    ans += math.comb(i, r)
                    r -= 1
                    if r < 0:
                        return ans
            return ans + (r == 0)

        if k == 0:
            return 1
        res = 0
        for p in range(1, L + 1):
            if d[p] == k - 1:
                res += f(p)
        return res - (k == 1)