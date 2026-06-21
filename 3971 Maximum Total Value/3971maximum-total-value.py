class Solution:
    def maxTotalValue(self, value: List[int], decay: List[int], m: int) -> int:
        MOD = 10**9 + 7
        n = len(value)

        def count_ge(x: int) -> int:
            total = 0
            for a, d in zip(value, decay):
                if a >= x:
                    total += (a - x) // d + 1
                    if total >= m:
                        return total
            return total

        def sum_first_terms(a: int, d: int, cnt: int) -> int:
            return cnt * a - d * cnt * (cnt - 1) // 2

        total_positive = 0
        total_positive_sum = 0

        for a, d in zip(value, decay):
            cnt = (a - 1) // d + 1
            total_positive += cnt
            total_positive_sum += sum_first_terms(a, d, cnt)

        if total_positive <= m:
            return total_positive_sum % MOD

        lo, hi = 1, max(value)

        while lo < hi:
            mid = (lo + hi + 1) // 2
            if count_ge(mid) >= m:
                lo = mid
            else:
                hi = mid - 1

        threshold = lo

        taken = 0
        ans = 0

        for a, d in zip(value, decay):
            if a > threshold:
                cnt = (a - (threshold + 1)) // d + 1
                taken += cnt
                ans += sum_first_terms(a, d, cnt)

        ans += (m - taken) * threshold

        return ans % MOD