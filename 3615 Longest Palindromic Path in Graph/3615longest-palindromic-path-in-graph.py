class Solution:
    def maxLen(self, n: int, e: List[List[int]], l: str) -> int:
        g = [[] for _ in range(n)]
        for u, v in e:
            g[u].append(v); g[v].append(u)
        q = deque(); vis = set(); ans = 1
        for i in range(n):
            m = 1 << i; st = (m, i ,i); q.append(st); vis.add(st)
        for u, v in e:
            if l[u] == l[v]:
                m = (1 << u) | (1 << v); st = (m, u, v); q.append(st); vis.add(st);ans = 2

        while q:
            m, u, v = q.popleft(); c = m.bit_count()
            if c > ans: ans = c
            for x in g[u]:
                if m >> x & 1: continue
                for y in g[v]:
                    if x == y or m >> y & 1: continue
                    if l[x] != l[y]: continue
                    nm = m | (1 << x) | (1 << y); st2 = (nm, x, y)
                    if st2 in vis: continue
                    vis.add(st2); q.append(st2)
        return ans
        