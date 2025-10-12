from typing import List
from collections import defaultdict

class Solution:
    def magicalSum(self, m: int, k: int, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)

        comb = [[0]*(m+1) for _ in range(m+1)]
        for i in range(m+1):
            comb[i][0] = comb[i][i] = 1
            for j in range(1, i):
                comb[i][j] = (comb[i-1][j-1] + comb[i-1][j]) % MOD

        powN = [[1]*(m+1) for _ in range(n)]
        for i in range(n):
            for c in range(1, m+1):
                powN[i][c] = (powN[i][c-1] * nums[i]) % MOD

        dp = defaultdict(int)
        dp[(m, 0, 0)] = 1

        for i in range(n):
            ndp = defaultdict(int)
            for (rem, carry, ones), val in dp.items():
                if val == 0:
                    continue
                for c in range(rem + 1):
                    new_rem = rem - c
                    s = carry + c
                    new_carry = s >> 1
                    bit = s & 1
                    new_ones = ones + bit
                    ways = comb[rem][c]
                    mult = powN[i][c]
                    ndp[(new_rem, new_carry, new_ones)] = (ndp[(new_rem, new_carry, new_ones)] + val * ways % MOD * mult) % MOD
            dp = ndp

        ans = 0
        for (rem, carry, ones), val in dp.items():
            if rem == 0:
                total_ones = ones + carry.bit_count()
                if total_ones == k:
                    ans = (ans + val) % MOD
        return ans
