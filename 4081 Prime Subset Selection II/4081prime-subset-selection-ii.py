class Solution:
    def maxPrimeSubset(self, n: int, s: int) -> list[int]:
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
        primes = [p for p in range(2, n + 1) if sieve[p]]
        m = len(primes)
        INF = float('inf')
        f = [[INF] * (s + 1) for _ in range(m + 1)]
        f[m][0] = 0
        for i in range(m - 1, -1, -1):
            p = primes[i]
            row = f[i]
            nxt = f[i + 1]
            for j in range(s + 1):
                best = nxt[j]
                if j >= p and nxt[j - p] + 1 < best:
                    best = nxt[j - p] + 1
                row[j] = best
        best_sum = 0
        for j in range(s, 1, -1):
            if f[0][j] != INF:
                best_sum = j
                break
        if best_sum == 0:
            return []
        ans = []
        j = best_sum
        c = f[0][j]
        i = 0
        while c > 0:
            for idx in range(i, m):
                p = primes[idx]
                if p <= j and f[idx + 1][j - p] == c - 1:
                    ans.append(p)
                    j -= p
                    c -= 1
                    i = idx + 1
                    break
        return ans