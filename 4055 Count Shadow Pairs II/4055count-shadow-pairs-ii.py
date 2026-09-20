from bisect import bisect_left
class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0

        val = nums
        prev = [0] * n
        total = 0
        bl = bisect_left

        work = [(0, n - 1, sorted(range(n - 1, -1, -1), key=val.__getitem__))]
        while work:
            lo, hi, sidx = work.pop()

            if hi - lo < 16:
                for j in range(lo + 1, hi + 1):
                    b = val[j]
                    r = 0
                    for i in range(j - 1, lo - 1, -1):
                        a = val[i]
                        if a < b and a >= r:
                            r = a
                            total += 1
                continue
            m = (lo + hi) >> 1
            left = [i for i in sidx if i <= m]
            right = [i for i in sidx if i > m]

            st = []
            for j in reversed(right):
                v = val[j]
                while st and st[-1] > j:
                    prev[st.pop()] = v
                st.append(j)
            for p in st:
                prev[p] = 0

            pos = []
            vs = []
            li = 0
            L = len(left)

            for j in right:
                b = val[j]
                while li < L:
                    i = left[li]
                    v = val[i]
                    if v >= b:
                        break
                    while pos and pos[-1] < i:
                        pos.pop()
                        vs.pop()
                    pos.append(i)
                    vs.append(v)
                    li += 1
                d = prev[j]
                if d:
                    total += len(vs) - bl(vs, d)
                else:
                    total += len(vs)
            work.append((lo, m, left))
            work.append((m + 1, hi, right))
        return total
