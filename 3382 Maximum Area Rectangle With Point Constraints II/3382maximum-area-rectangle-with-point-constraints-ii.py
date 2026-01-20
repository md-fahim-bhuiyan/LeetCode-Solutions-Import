class SegmentTree:
    def __init__(self, n, inf):
        self.n = n
        self.inf = inf
        self.t = [inf] * (4 * n)
    def update(self, i, v):
        def u(p, l, r):
            if l == r:
                self.t[p] = v
                return
            m = (l + r) // 2
            if i <= m:
                u(p*2+1, l, m)
            else:
                u(p*2+2, m+1, r)
            self.t[p] = max(self.t[p*2+1], self.t[p*2+2])
        u(0, 0, self.n - 1)
    def query(self, i, j):
        def q(p, l, r):
            if i <= l and r <= j:
                return self.t[p]
            if r < i or j < l:
                return self.inf
            m = (l + r) // 2
            return max(q(p*2+1, l, m), q(p*2+2, m+1, r))
        return q(0, 0, self.n - 1)
class Solution:
    def maxRectangleArea(self, xCoord, yCoord):
        pts = sorted(zip(xCoord, yCoord))
        ys = sorted(set(yCoord))
        idx = {y: i for i, y in enumerate(ys)}
        st = SegmentTree(len(ys), -1)
        last = {}
        ans = -1
        px, py = pts[0]
        for x, y in pts[1:]:
            if py in last and y in last:
                xl = last[y]
                if px == x and last[py] == xl:
                    if xl > st.query(idx[py] + 1, idx[y] - 1):
                        ans = max(ans, (y - py) * (x - xl))
            last[py] = px
            st.update(idx[py], px)
            px, py = x, y
        return ans