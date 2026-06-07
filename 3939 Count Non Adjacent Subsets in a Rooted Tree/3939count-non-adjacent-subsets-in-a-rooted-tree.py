mod = int(1e9 + 7)
class Solution:
    def countValidSubsets(self, p: List[int], a: List[int], k: int) -> int:
        n = len(p)
        g = [[] for _ in range(n)]
        for i in range(1, n):
            g[p[i]].append(i)
        f0 = [[0] * k for _ in range(n)]
        f1 = [[0] * k for _ in range(n)]
        def merge(a, b):
            res = [0] * k
            for i in range(k):
                if a[i]:
                    for j in range(k):
                        if b[j]:
                            res[(i + j) % k] += a[i] * b[j]
                            res[(i + j) % k] %= mod
            return res
        def dfs(x):
            f0[x][0] = 1
            f1[x][a[x] % k] = 1
            for y in g[x]:
                dfs(y)
                t = [f0[y][i] + f1[y][i] for i in range(k)]
                f0[x] = merge(f0[x], t)
                f1[x] = merge(f1[x], f0[y])
        dfs(0)
        res = f0[0][0] + f1[0][0] - 1
        return res % mod