MOD = 10**9 + 7


class Solution:
    def numberOfWays(self, n: int, limit: list[int]) -> int:
        m = len(limit)

        # R[i] is the max split index allowed by color i (as first segment)
        R = [min(n - 1, x) for x in limit]

        # L[j] is the min split index allowed by color j (as second segment)
        # If color j is 2nd segment, it takes n-x sheets.
        # 1 <= n-x <= limit[j]  =>  n - limit[j] <= x <= n - 1
        # Also x >= 1. So max(1, n - limit[j]).
        L = [max(1, n - x) for x in limit]

        # Sort L for binary search
        sorted_L = sorted(L)

        # Prefix sums for sorted_L to compute sums in O(1)
        prefix_L = [0] * (m + 1)
        for i in range(m):
            prefix_L[i + 1] = prefix_L[i] + sorted_L[i]

        total_ways = 0

        # 1. Calculate combinations for ALL pairs (i, j) including i == j
        for i in range(m):
            val = R[i]

            # Find count of L values <= val
            # bisect_right returns insertion point after the last element <= val
            count = bisect.bisect_right(sorted_L, val)

            if count > 0:
                # Contribution logic:
                # For each valid j, ways = (R[i] + 1) - L[j]
                # Sum over valid j = count * (R[i] + 1) - sum(valid L values)
                term = (count * (val + 1)) - prefix_L[count]
                total_ways = (total_ways + term) % MOD

        # 2. Subtract the cases where i == j (same color used twice)
        for i in range(m):
            overlap = max(0, R[i] - L[i] + 1)
            total_ways = (total_ways - overlap + MOD) % MOD

        return total_ways