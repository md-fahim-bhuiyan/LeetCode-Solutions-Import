from typing import List

class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        ugly = [1]
        k = len(primes)
        idx = [0] * k

        for _ in range(1, n):
            next_vals = [primes[i] * ugly[idx[i]] for i in range(k)]
            next_ugly = min(next_vals)
            ugly.append(next_ugly)
            for i in range(k):
                if next_vals[i] == next_ugly:
                    idx[i] += 1
        return ugly[-1]
