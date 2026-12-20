class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n, M = len(nums), max(nums)
        L, R, st = [-1] * n, [n] * n, []
        for i, x in enumerate(nums):
            while st and nums[st[-1]] > x:
                R[st.pop()] = i
            L[i] = st[-1] if st else -1
            st.append(i)
        pos = [-1] * (M + 1)
        for i, x in enumerate(nums):
            pos[x] = i
        buckets = [[] for _ in range(M + 1)]
        for m in range(1, M // 2 + 1):
            i = pos[m]
            if i >= 0:
                for T in range(2 * m, M + 1, m):
                    buckets[T].append(i)
        lp = list(range(n + 1))
        rp = list(range(n + 1))
        def findL(x):
            r = x
            while lp[r] != r: r = lp[r]
            while lp[x] != r: lp[x], x = r, lp[x]
            return r
        def findR(x):
            r = x
            while rp[r] != r: r = rp[r]
            while rp[x] != r: rp[x], x = r, rp[x]
            return r
        ans = n * (n + 1) // 2
        for T in range(2, M + 1):
            d = pos[T - 1]
            if d >= 0:
                lp[d + 1] = d
                rp[d] = d + 1
            for i in buckets[T]:
                p = findL(i) - 1
                q = findR(i + 1)
                l, r = L[i], R[i]
                ans += (i - l) * (r - i) - (i - max(l, p)) * (min(r, q) - i)
        return ans