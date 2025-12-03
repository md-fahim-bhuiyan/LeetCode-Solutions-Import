from typing import List

class PST:
    __slots__ = ("L", "R", "C", "S", "M")
    def __init__(self, m: int):
        self.M = m
        self.L = [0]
        self.R = [0]
        self.C = [0]
        self.S = [0]

    def _new(self, prev: int) -> int:
        self.L.append(self.L[prev])
        self.R.append(self.R[prev])
        self.C.append(self.C[prev])
        self.S.append(self.S[prev])
        return len(self.C) - 1

    def add(self, prev: int, pos: int, val: int) -> int:
        l = 0
        r = self.M - 1
        cur = self._new(prev)
        root = cur
        while True:
            self.C[cur] += 1
            self.S[cur] += val
            if l == r:
                break
            m = (l + r) >> 1
            if pos <= m:
                p = self.L[prev]
                nxt = self._new(p)
                self.L[cur] = nxt
                cur = nxt
                prev = p
                r = m
            else:
                p = self.R[prev]
                nxt = self._new(p)
                self.R[cur] = nxt
                cur = nxt
                prev = p
                l = m + 1
        return root

    def kth_pref(self, rnode: int, lnode: int, k: int):
        l = 0
        r = self.M - 1
        acc_cnt = 0
        acc_sum = 0
        while True:
            if l == r:
                dc = self.C[rnode] - self.C[lnode]
                ds = self.S[rnode] - self.S[lnode]
                acc_cnt += dc
                acc_sum += ds
                return l, acc_cnt, acc_sum
            m = (l + r) >> 1
            leftR = self.L[rnode]
            leftL = self.L[lnode]
            cnt_left = self.C[leftR] - self.C[leftL]
            if k <= cnt_left:
                rnode = leftR
                lnode = leftL
                r = m
            else:
                acc_cnt += cnt_left
                acc_sum += self.S[leftR] - self.S[leftL]
                k -= cnt_left
                rnode = self.R[rnode]
                lnode = self.R[lnode]
                l = m + 1


class Solution:
    def minOperations(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        n = len(nums)
        step = k
        mods = [x % step for x in nums]
        end = [0] * n
        for i in range(n - 1, -1, -1):
            if i == n - 1 or mods[i] != mods[i + 1]:
                end[i] = i
            else:
                end[i] = end[i + 1]

        base = [x // step for x in nums]
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + base[i]

        vals = sorted(set(base))
        m = len(vals)
        comp = {v: i for i, v in enumerate(vals)}
        idxs = [comp[v] for v in base]

        pst = PST(m)
        roots = [0] * (n + 1)
        for i in range(n):
            roots[i + 1] = pst.add(roots[i], idxs[i], base[i])

        ans = []
        for l, r in queries:
            if end[l] < r:
                ans.append(-1)
                continue
            tot = r - l + 1
            rk = (tot + 1) >> 1
            mid_idx, cnt_le, sum_le = pst.kth_pref(roots[r + 1], roots[l], rk)
            med = vals[mid_idx]
            sum_tot = pref[r + 1] - pref[l]
            cost = med * cnt_le - sum_le + (sum_tot - sum_le) - med * (tot - cnt_le)
            ans.append(cost)
        return ans