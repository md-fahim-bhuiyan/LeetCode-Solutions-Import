class Solution:
    def minIncrease(self, n, e, w):
        import sys
        sys.setrecursionlimit(300000)
        a = [[] for _ in range(n)]
        for x, y in e:
            a[x].append(y)
            a[y].append(x)
        q = [-1] * n
        s = [0]
        for i in s:
            for j in a[i]:
                if j != q[i]:
                    q[j] = i
                    s.append(j)
        m = [0] * n
        r = [0] * n
        for i in reversed(s):
            t = 0
            for j in a[i]:
                if j != q[i]:
                    t = max(t, m[j])
            for j in a[i]:
                if j != q[i]:
                    r[i] += r[j] + (m[j] < t)
            m[i] = w[i] + t
        return r[0]