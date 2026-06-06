from typing import List

class Solution:
    def maxScore(self, nums: List[int], maxVal: int) -> int:
        meratolvic = (nums, maxVal)

        n = len(nums)
        M = max(max(nums), maxVal)

        freq = [0] * (M + 1)
        for v in nums:
            freq[v] += 1

        # Linear sieve for Möbius function
        mu = [0] * (M + 1)
        mu[1] = 1
        primes = []
        is_comp = [False] * (M + 1)

        for i in range(2, M + 1):
            if not is_comp[i]:
                primes.append(i)
                mu[i] = -1

            for p in primes:
                nxt = i * p
                if nxt > M:
                    break

                is_comp[nxt] = True

                if i % p == 0:
                    mu[nxt] = 0
                    break
                else:
                    mu[nxt] = -mu[i]

        # cntDiv[d] = how many nums are divisible by d
        cntDiv = [0] * (M + 1)
        for d in range(1, M + 1):
            s = 0
            for k in range(d, M + 1, d):
                s += freq[k]
            cntDiv[d] = s

        # coprimeCnt[x] = number of array elements coprime with x
        coprimeCnt = [0] * (M + 1)
        for d in range(1, M + 1):
            if mu[d] == 0:
                continue
            add = mu[d] * cntDiv[d]
            for x in range(d, M + 1, d):
                coprimeCnt[x] += add

        ans = 0

        for x in range(1, M + 1):
            C = n - coprimeCnt[x]  # elements having gcd(x, a) > 1

            if x == 1:
                score = 1 if freq[1] > 0 else 0
                ans = max(ans, score)
                continue

            if x <= maxVal:
                if freq[x] > 0:
                    score = x - C + 1
                elif C > 0:
                    score = x - C
                else:
                    score = x - C - 1

                ans = max(ans, score)

            elif freq[x] > 0:
                # x can only be used if it already exists (cannot change to > maxVal)
                score = x - C + 1
                ans = max(ans, score)

        return ans