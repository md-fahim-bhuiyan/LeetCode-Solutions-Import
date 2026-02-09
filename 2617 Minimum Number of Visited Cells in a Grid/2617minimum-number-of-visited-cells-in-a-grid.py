import math

class SegmentTree:
    def __init__(self, size):
        self.n = size
        self.tree = [float('inf')] * (2 * self.n)

    def update(self, i, val):
        i += self.n
        if self.tree[i] <= val: return
        self.tree[i] = val
        while i > 1:
            self.tree[i >> 1] = min(self.tree[i], self.tree[i ^ 1])
            i >>= 1

    def query(self, l, r):
        res = float('inf')
        l += self.n
        r += self.n
        while l < r:
            if l & 1:
                res = min(res, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                res = min(res, self.tree[r])
            l >>= 1
            r >>= 1
        return res

class Solution:
    def minimumVisitedCells(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if m == 1 and n == 1: return 1
        
        row_trees = [SegmentTree(n) for _ in range(m)]
        col_trees = [SegmentTree(m) for _ in range(n)]
        
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if r == m - 1 and c == n - 1:
                    steps = 1
                else:
                    res_row = row_trees[r].query(c + 1, min(c + grid[r][c] + 1, n))
                    res_col = col_trees[c].query(r + 1, min(r + grid[r][c] + 1, m))
                    
                    steps = min(res_row, res_col) + 1
                
                if steps < float('inf'):
                    row_trees[r].update(c, steps)
                    col_trees[c].update(r, steps)
                    
        ans = row_trees[0].query(0, 1)
        return ans if ans < float('inf') else -1