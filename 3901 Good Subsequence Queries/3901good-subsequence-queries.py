import math

class Solution:
    def countGoodSubseq(self, nums: list[int], p: int, queries: list[list[int]]) -> int:
        n = len(nums)
        LIM = 50000

        spf = list(range(LIM + 1))
        for x in range(2, int(LIM ** 0.5) + 1):
            if spf[x] == x:
                step = x
                start = x * x
                for y in range(start, LIM + 1, step):
                    if spf[y] == y:
                        spf[y] = x

        fact_cache = {0: [], 1: []}

        def get_primes(x):
            if x in fact_cache:
                return fact_cache[x]
            cur = x
            out = []
            while cur > 1:
                q = spf[cur]
                out.append(q)
                while cur % q == 0:
                    cur //= q
            fact_cache[x] = out
            return out

        all_xor = 0
        for i in range(n):
            all_xor ^= i

        vals = [0] * n
        cnt_ok = 0

        cnt_prime = {}
        xor_prime = {}
        hit = [0] * n
        covered = 0

        size = 1
        while size < n:
            size <<= 1
        seg = [0] * (2 * size)

        def add_cover(idx):
            nonlocal covered
            hit[idx] += 1
            if hit[idx] == 1:
                covered += 1

        def remove_cover(idx):
            nonlocal covered
            hit[idx] -= 1
            if hit[idx] == 0:
                covered -= 1

        def before_change(pr):
            c = cnt_prime.get(pr, 0)
            if c == n - 1:
                miss = all_xor ^ xor_prime[pr]
                remove_cover(miss)

        def after_change(pr):
            c = cnt_prime.get(pr, 0)
            if c == n - 1:
                miss = all_xor ^ xor_prime[pr]
                add_cover(miss)

        for i, v in enumerate(nums):
            if v % p == 0:
                z = v // p
                vals[i] = z
                cnt_ok += 1
                for pr in get_primes(z):
                    cnt_prime[pr] = cnt_prime.get(pr, 0) + 1
                    xor_prime[pr] = xor_prime.get(pr, 0) ^ i
            seg[size + i] = vals[i]

        for i in range(size - 1, 0, -1):
            seg[i] = math.gcd(seg[i << 1], seg[i << 1 | 1])

        for pr, c in cnt_prime.items():
            if c == n - 1:
                miss = all_xor ^ xor_prime[pr]
                add_cover(miss)

        ans = 0

        for idx, val in queries:
            old = vals[idx]
            new = val // p if val % p == 0 else 0

            if old != new:
                old_pr = get_primes(old)
                new_pr = get_primes(new)

                changed = set(old_pr)
                changed.update(new_pr)

                for pr in changed:
                    before_change(pr)

                if old > 0:
                    cnt_ok -= 1
                    for pr in old_pr:
                        cnt_prime[pr] -= 1
                        xor_prime[pr] ^= idx
                        if cnt_prime[pr] == 0:
                            del cnt_prime[pr]
                            del xor_prime[pr]

                vals[idx] = new
                pos = size + idx
                seg[pos] = new
                pos >>= 1
                while pos:
                    seg[pos] = math.gcd(seg[pos << 1], seg[pos << 1 | 1])
                    pos >>= 1

                if new > 0:
                    cnt_ok += 1
                    for pr in new_pr:
                        cnt_prime[pr] = cnt_prime.get(pr, 0) + 1
                        xor_prime[pr] = xor_prime.get(pr, 0) ^ idx

                for pr in changed:
                    after_change(pr)

            g = seg[1]

            ok = False
            if g == 1:
                if cnt_ok < n:
                    ok = True
                else:
                    ok = covered < n

            if ok:
                ans += 1

        return ans