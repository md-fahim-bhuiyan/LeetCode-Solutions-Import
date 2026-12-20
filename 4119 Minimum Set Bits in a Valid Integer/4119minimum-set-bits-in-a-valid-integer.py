class Solution:
    def minSetBits(self, nums: list[int], k: int) -> int:
        n = len(nums)
        B = max(nums).bit_length()
        full = (1 << B) - 1

        # sliding-window AND via block prefix/suffix
        pre, suf = nums[:], nums[:]
        for i in range(1, n):
            if i % k:
                pre[i] &= pre[i - 1]
        for i in range(n - 2, -1, -1):
            if (i + 1) % k:
                suf[i] &= suf[i + 1]

        bad = bytearray(1 << B)
        for i in range(n - k + 1):
            x = suf[i] & pre[i + k - 1]
            if x == 0:
                return -1
            bad[full ^ x] = 1          # y & x == 0  <=>  y ⊆ ~x

        # SOS: mark every subset of a bad mask as bad
        for b in range(B):
            bit = 1 << b
            for m in range(1 << B):
                if m & bit and bad[m]:
                    bad[m ^ bit] = 1

        return min(m.bit_count() for m in range(1, 1 << B) if not bad[m])