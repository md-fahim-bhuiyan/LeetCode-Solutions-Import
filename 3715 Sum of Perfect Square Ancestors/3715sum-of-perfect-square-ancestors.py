from typing import List
from collections import defaultdict

class Solution:
    def sumOfAncestors(self, n: int, edges: List[List[int]], nums: List[int]) -> int:
        mx = max(nums)
        spf = list(range(mx + 1))
        for i in range(2, int(mx ** 0.5) + 1):
            if spf[i] == i:
                step = i
                start = i * i
                for j in range(start, mx + 1, step):
                    if spf[j] == j:
                        spf[j] = i

        def squarefree(x: int) -> int:
            res = 1
            while x > 1:
                p = spf[x]
                cnt = 0
                while x % p == 0:
                    x //= p
                    cnt ^= 1
                if cnt:
                    res *= p
            return res

        key = [squarefree(x) for x in nums]
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        freq = defaultdict(int)
        ans = 0
        stack = [(0, -1, 0)]
        while stack:
            u, p, state = stack.pop()
            if state == 0:
                ans += freq[key[u]]
                freq[key[u]] += 1
                stack.append((u, p, 1))
                for v in g[u]:
                    if v != p:
                        stack.append((v, u, 0))
            else:
                freq[key[u]] -= 1
                if freq[key[u]] == 0:
                    del freq[key[u]]
        return ans
