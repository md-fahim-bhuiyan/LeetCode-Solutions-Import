class Solution:
    def nthSmallest(self, n: int, k: int) -> int:
        from math import comb
        ans = 0
        remaining = k
        max_bit = 50

        for bit in range(max_bit - 1, -1, -1):
            if remaining == 0:
                break
            cnt = comb(bit, remaining)
            if n > cnt:
                n -= cnt
                ans |= (1 << bit)
                remaining -= 1
        return ans