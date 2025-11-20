from typing import List
from collections import defaultdict

class Solution:
    def kthSmallest(self, p: List[int], v: List[int], q: List[List[int]]) -> List[int]:
        n = len(p); a = [[] for _ in range(n)]
        for i, x in enumerate(p): 
            if x != -1: a[x].append(i)
        T, M = 20, [{}, 0]; f = [0] * (1 << T)
        
        def add(x): 
            t = M; t[1] += 1
            for i in range(T-1, -1, -1):
                b = (x >> i) & 1
                if b not in t[0]: t[0][b] = [{}, 0]
                t = t[0][b]; t[1] += 1
                
        def rem(x):
            t = M; t[1] -= 1
            for i in range(T-1, -1, -1):
                b = (x >> i) & 1
                t = t[0][b]; t[1] -= 1

        def kth(k):
            if k <= 0 or k > M[1]: return -1
            t, r = M, 0
            for i in range(T-1, -1, -1):
                c0 = t[0].get(0, [{}, 0])[1]
                if k <= c0: t = t[0][0]
                else:
                    k -= c0; r |= (1 << i)
                    if 1 not in t[0]: return -1
                    t = t[0][1]
            return r

        x = [0]*n; sz = [0]*n
        def pre(u, px):
            x[u] = px ^ v[u]; s = 1
            for y in a[u]: s += pre(y, x[u])
            sz[u] = s; return s
        pre(0, 0)

        qm = [[] for _ in range(n)]
        for i, (u, k) in enumerate(q): qm[u].append((k, i))
        ans = [-1]*len(q)

        def add_sub(u):
            s = [u]; h = 0
            while h < len(s):
                z = s[h]; h += 1
                if f[x[z]] == 0: add(x[z])
                f[x[z]] += 1
                s += a[z]

        def rem_sub(u):
            s = [u]; h = 0
            while h < len(s):
                z = s[h]; h += 1
                f[x[z]] -= 1
                if f[x[z]] == 0: rem(x[z])
                s += a[z]

        def dfs(u, keep):
            hc, ms = -1, -1
            for y in a[u]:
                if sz[y] > ms: ms, hc = sz[y], y
            for y in a[u]:
                if y != hc: dfs(y, 0)
            if hc != -1: dfs(hc, 1)
            if f[x[u]] == 0: add(x[u])
            f[x[u]] += 1
            for y in a[u]:
                if y != hc: add_sub(y)
            for k, i in qm[u]: ans[i] = kth(k)
            if not keep: rem_sub(u)

        dfs(0, 0)
        return ans