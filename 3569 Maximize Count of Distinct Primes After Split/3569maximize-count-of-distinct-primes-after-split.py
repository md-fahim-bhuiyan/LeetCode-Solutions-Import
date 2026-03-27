from collections import defaultdict
from bisect import bisect_left, insort

class SegmentTree:
    def __init__(self, n):
        self.n = n
        self.maxv = [0] * (4 * n)
        self.lazy = [0] * (4 * n)

    def push(self, node):
        if self.lazy[node] != 0:
            for child in (node*2, node*2+1):
                self.maxv[child] += self.lazy[node]
                self.lazy[child] += self.lazy[node]
            self.lazy[node] = 0

    def update(self, node, l, r, ql, qr, val):
        if ql > r or qr < l:
            return
        if ql <= l and r <= qr:
            self.maxv[node] += val
            self.lazy[node] += val
            return
        self.push(node)
        mid = (l + r) // 2
        self.update(node*2, l, mid, ql, qr, val)
        self.update(node*2+1, mid+1, r, ql, qr, val)
        self.maxv[node] = max(self.maxv[node*2], self.maxv[node*2+1])

    def range_add(self, l, r, val):
        if l <= r:
            self.update(1, 1, self.n-1, l, r, val)

    def query(self):
        return self.maxv[1]


class Solution:
    def maximumCount(self, nums, queries):
        MAX = 100001
        
        # -------- sieve --------
        is_prime = [True] * MAX
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(MAX**0.5) + 1):
            if is_prime[i]:
                for j in range(i*i, MAX, i):
                    is_prime[j] = False
        
        n = len(nums)
        pos = defaultdict(list)

        # build positions
        for i, v in enumerate(nums):
            if is_prime[v]:
                pos[v].append(i)

        seg = SegmentTree(n)

        def add_prime(p):
            if len(pos[p]) >= 2:
                L = pos[p][0]
                R = pos[p][-1]
                seg.range_add(L+1, R, 1)

        def remove_prime(p):
            if len(pos[p]) >= 2:
                L = pos[p][0]
                R = pos[p][-1]
                seg.range_add(L+1, R, -1)

        # initialize
        for p in pos:
            add_prime(p)

        total_distinct = len(pos)

        res = []

        for idx, val in queries:
            old = nums[idx]

            # ---- remove old value ----
            if is_prime[old]:
                remove_prime(old)
                lst = pos[old]
                i = bisect_left(lst, idx)
                lst.pop(i)
                if lst:
                    add_prime(old)
                else:
                    total_distinct -= 1
                    del pos[old]

            # ---- add new value ----
            nums[idx] = val
            if is_prime[val]:
                if val in pos:
                    remove_prime(val)
                    insort(pos[val], idx)
                    add_prime(val)
                else:
                    pos[val] = [idx]
                    total_distinct += 1

            # ---- compute answer ----
            res.append(total_distinct + seg.query())

        return res