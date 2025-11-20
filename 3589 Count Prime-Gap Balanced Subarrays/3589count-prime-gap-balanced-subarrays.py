import math
from typing import List
from collections import deque

class Solution:
    def primeSubarray(self, a: List[int], k: int) -> int:
        m, p = 50000, [0, 0] + [1]*49999
        for i in range(2, int(math.sqrt(m)) + 1):
            if p[i]: p[i*i:m+1:i] = [0]*len(range(i*i, m+1, i))
        z = [(v, i) for i, v in enumerate(a) if v <= m and p[v]]
        n, t, l = len(z), 0, 0
        if n < 2: return 0
        mi, ma = deque(), deque()
        for r in range(n):
            while mi and z[mi[-1]][0] >= z[r][0]: mi.pop()
            while ma and z[ma[-1]][0] <= z[r][0]: ma.pop()
            mi.append(r); ma.append(r)
            while z[ma[0]][0] - z[mi[0]][0] > k:
                if mi[0] == l: mi.popleft()
                if ma[0] == l: ma.popleft()
                l += 1
            if l < r:
                x = z[l-1][1] if l else -1
                s = z[r-1][1] - x
                e = (z[r+1][1] if r+1 < n else len(a)) - z[r][1]
                t += s * e
        return t