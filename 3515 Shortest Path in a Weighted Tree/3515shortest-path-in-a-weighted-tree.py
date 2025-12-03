class Fenw:
    def __init__(self, n):
        self.n = n
        self.a = [0] * (n + 1)
    def upd(self, i, v):
        i += 1
        while i <= self.n:
            self.a[i] += v
            i += i & -i
    def query(self, i):
        s = 0
        i += 1
        while i:
            s += self.a[i]
            i -= i & -i
        return s
    def range_upd(self, l, r, v):
        self.upd(l, v)
        self.upd(r + 1, -v)

class Solution:
    def treeQueries(self, n: int, edges: list, queries: list) -> list:
        g = [[] for _ in range(n + 1)]
        dc = {}
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
            dc[(u, v)] = w
            dc[(v, u)] = w
        x1 = [0] * (n + 1)
        x2 = [0] * (n + 1)
        x3 = [0] * (n + 1)
        x4 = [0] * (n + 1)
        x5 = [0] * (n + 1)
        x6 = [0] * n
        t = 0
        sc = [1]
        x1[1] = -1
        ls = []
        while sc:
            u = sc.pop()
            if u > 0:
                x3[u] = t
                x6[t] = u
                t += 1
                ls.append(u)
                sc.append(-u)
                for v, w in g[u]:
                    if v == x1[u]:
                        continue
                    x1[v] = u
                    x2[v] = x2[u] + 1
                    x5[v] = x5[u] + w
                    sc.append(v)
            else:
                u = -u
                x4[u] = t - 1
        fenw = Fenw(n)
        ans = []
        for q in queries:
            if q[0] == 1:
                _, u, v, w_new = q
                if x1[u] == v:
                    child = u
                else:
                    child = v
                ww = dc[(u, v)]
                diff = w_new - ww
                dc[(u, v)] = w_new
                dc[(v, u)] = w_new
                fenw.range_upd(x3[child], x4[child], diff)
            else:
                _, x = q
                res = x5[x] + fenw.query(x3[x])
                ans.append(res)
        return ans