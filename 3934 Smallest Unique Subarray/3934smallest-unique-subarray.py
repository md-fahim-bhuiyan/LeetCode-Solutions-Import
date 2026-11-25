from collections import Counter
from typing import List


class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # Double hashing parameters to avoid collisions
        MOD1, MOD2 = 1_000_000_007, 1_000_000_009
        BASE1, BASE2 = 131_542_391, 265_443_576

        # Precompute prefix hashes and powers
        h1 = [0] * (n + 1)
        h2 = [0] * (n + 1)
        p1 = [1] * (n + 1)
        p2 = [1] * (n + 1)

        for i, x in enumerate(nums):
            h1[i + 1] = (h1[i] * BASE1 + x) % MOD1
            h2[i + 1] = (h2[i] * BASE2 + x) % MOD2
            p1[i + 1] = (p1[i] * BASE1) % MOD1
            p2[i + 1] = (p2[i] * BASE2) % MOD2

        def has_unique_of_length(length: int) -> bool:
            seen_once = set()
            seen_multiple = set()
            pow1 = p1[length]
            pow2 = p2[length]

            for i in range(n - length + 1):
                val1 = (h1[i + length] - h1[i] * pow1) % MOD1
                val2 = (h2[i + length] - h2[i] * pow2) % MOD2
                key = (val1 << 32) | val2

                if key in seen_multiple:
                    continue
                if key in seen_once:
                    seen_once.remove(key)
                    seen_multiple.add(key)
                else:
                    seen_once.add(key)

            return len(seen_once) > 0

        low, high = 1, n
        ans = n
        while low <= high:
            mid = (low + high) // 2
            if has_unique_of_length(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans