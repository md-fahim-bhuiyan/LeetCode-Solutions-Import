from typing import List

class Solution:
    def countCoprime(self, mat: List[List[int]]) -> int:
        M = 1000000007
        U = max(max(r) for r in mat)
        mu = [0] * (U + 1)
        mu[1] = 1
        p, vis = [], [0] * (U + 1)
        for i in range(2, U + 1):
            if not vis[i]:
                p.append(i)
                mu[i] = -1
            for q in p:
                v = i * q
                if v > U: break
                vis[v] = 1
                if i % q == 0:
                    mu[v] = 0
                    break
                mu[v] = -mu[i]
        divs = [[] for _ in range(U + 1)]
        for d in range(1, U + 1):
            for m in range(d, U + 1, d):
                divs[m].append(d)
        P = [1] * (U + 1)
        mul = lambda a, b, mod=M: (a * b) % mod
        for row in mat:
            cnt = [0] * (U + 1)
            for x in row:
                cnt[x] += 1
            cur = [0] * (U + 1)
            for x in range(1, U + 1):
                c = cnt[x]
                if c:
                    for d in divs[x]:
                        cur[d] += c
            for d in range(1, U + 1):
                P[d] = mul(P[d], cur[d])
        ans = 0
        for d in range(1, U + 1):
            if mu[d]:
                ans = (ans + mu[d] * P[d]) % M
        return ans % M