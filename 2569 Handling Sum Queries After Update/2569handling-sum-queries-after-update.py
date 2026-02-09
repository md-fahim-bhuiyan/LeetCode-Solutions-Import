class SegmentTree:
    def __init__(self, data):
        self.n = len(data)
        self.count1 = [0] * (4 * self.n)
        self.lazy = [False] * (4 * self.n)
        self._build(data, 1, 0, self.n - 1)

    def _build(self, data, node, start, end):
        if start == end:
            self.count1[node] = data[start]
            return
        mid = (start + end) // 2
        self._build(data, 2 * node, start, mid)
        self._build(data, 2 * node + 1, mid + 1, end)
        self.count1[node] = self.count1[2 * node] + self.count1[2 * node + 1]

    def _push(self, node, start, end):
        if self.lazy[node]:
            mid = (start + end) // 2
            self.count1[2 * node] = (mid - start + 1) - self.count1[2 * node]
            self.lazy[2 * node] = not self.lazy[2 * node]
            self.count1[2 * node + 1] = (end - mid) - self.count1[2 * node + 1]
            self.lazy[2 * node + 1] = not self.lazy[2 * node + 1]
            self.lazy[node] = False

    def update(self, node, start, end, l, r):
        if start > end or start > r or end < l:
            return
        if start >= l and end <= r:
            self.count1[node] = (end - start + 1) - self.count1[node]
            self.lazy[node] = not self.lazy[node]
            return
        self._push(node, start, end)
        mid = (start + end) // 2
        self.update(2 * node, start, mid, l, r)
        self.update(2 * node + 1, mid + 1, end, l, r)
        self.count1[node] = self.count1[2 * node] + self.count1[2 * node + 1]

class Solution:
    def handleQuery(self, nums1, nums2, queries):
        n = len(nums1)
        st = SegmentTree(nums1)
        res_sum = sum(nums2)
        ans = []
        for q in queries:
            if q[0] == 1:
                st.update(1, 0, n - 1, q[1], q[2])
            elif q[0] == 2:
                res_sum += q[1] * st.count1[1]
            else:
                ans.append(res_sum)
        return ans