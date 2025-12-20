import math

class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.kInf = 10**15  # Use a sufficiently large value
        # Each node stores a 2x2 matrix:
        # [0][0]: Neither boundary selected
        # [0][1]: Left not selected, Right selected
        # [1][0]: Left selected, Right not selected
        # [1][1]: Both selected
        self.tree = [[[0] * 2 for _ in range(2)] for _ in range(4 * self.n)]
        self._build(nums, 0, 0, self.n - 1)

    def _merge(self, a, b):
        res = [[0, 0], [0, 0]]
        # To avoid adjacent elements being picked at the junction:
        # We cannot pick both the right side of 'a' and the left side of 'b'.
        for l in range(2):
            for r in range(2):
                res[l][r] = max(
                    a[l][0] + b[0][r], # Neither selected at junction
                    a[l][1] + b[0][r], # Left node's right selected
                    a[l][0] + b[1][r]  # Right node's left selected
                )
        return res

    def _build(self, nums, node, lo, hi):
        if lo == hi:
            # Base case: single element
            # [0][0]: Not picking the element (sum 0)
            # [1][1]: Picking the element (sum nums[lo])
            # [0][1] and [1][0]: Impossible for a single element
            self.tree[node] = [[0, -self.kInf], [-self.kInf, nums[lo]]]
            return
        
        mid = (lo + hi) // 2
        self._build(nums, 2 * node + 1, lo, mid)
        self._build(nums, 2 * node + 2, mid + 1, hi)
        self.tree[node] = self._merge(self.tree[2 * node + 1], self.tree[2 * node + 2])

    def update(self, i, val):
        self._update(0, 0, self.n - 1, i, val)

    def _update(self, node, lo, hi, i, val):
        if lo == hi:
            self.tree[node] = [[0, -self.kInf], [-self.kInf, val]]
            return
        mid = (lo + hi) // 2
        if i <= mid:
            self._update(2 * node + 1, lo, mid, i, val)
        else:
            self._update(2 * node + 2, mid + 1, hi, i, val)
        self.tree[node] = self._merge(self.tree[2 * node + 1], self.tree[2 * node + 2])

    def query_root(self):
        res = self.tree[0]
        return max(res[0][0], res[0][1], res[1][0], res[1][1])

class Solution:
    def maximumSumSubsequence(self, nums: list[int], queries: list[list[int]]) -> int:
        MOD = 1_000_000_007
        st = SegmentTree(nums)
        total_ans = 0
        
        for pos, val in queries:
            st.update(pos, val)
            total_ans = (total_ans + st.query_root()) % MOD
            
        return total_ans