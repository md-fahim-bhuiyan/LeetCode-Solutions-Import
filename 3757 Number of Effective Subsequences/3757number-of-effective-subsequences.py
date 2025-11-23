class Solution:
    def countEffective(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)

        OR_all = 0
        for x in nums:
            OR_all |= x

        bits = []
        for b in range(20):
            if (OR_all >> b) & 1:
                bits.append(b)

        k = len(bits)
        idx = {b:i for i,b in enumerate(bits)}

        freq = [0] * (1 << k)
        for x in nums:
            bm = 0
            for b in bits:
                if (x >> b) & 1:
                    bm |= 1 << idx[b]
            freq[bm] += 1

        F = freq[:]
        for i in range(k):
            for mask in range(1 << k):
                if mask & (1 << i):
                    F[mask] += F[mask ^ (1 << i)]

        pow2 = [1] * (n + 1)
        for i in range(1, n + 1):
            pow2[i] = pow2[i-1] * 2 % MOD

        ans = 0
        full = (1 << k) - 1

        for mask in range(1, 1 << k):
            comp = full ^ mask
            need = n - F[comp]
            ways = pow2[n - need]
            if mask.bit_count() & 1:
                ans = (ans + ways) % MOD
            else:
                ans = (ans - ways) % MOD
        return ans % MOD