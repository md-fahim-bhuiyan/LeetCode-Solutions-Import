class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        if n < 2:
            return []
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        i = 2
        while i * i <= n:
            if sieve[i]:
                for j in range(i * i, n + 1, i):
                    sieve[j] = False
            i += 1
        ans = []
        total = 0
        for p in range(2, n + 1):
            if sieve[p]:
                if total + p > s:
                    break
                total += p
                ans.append(p)
        return ans