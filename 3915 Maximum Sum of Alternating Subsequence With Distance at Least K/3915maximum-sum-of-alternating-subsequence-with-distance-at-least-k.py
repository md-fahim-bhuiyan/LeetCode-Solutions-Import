class Solution:
    def maxAlternatingSum(self, a: list[int], k: int) -> int:
        n = len(a)
        m = 100005
        b1 = [0] * (m + 1)
        b2 = [0] * (m + 1)
        ans = 0
        dp = []
        for i in range(n):
            if i >= k:
                p, v, s = dp[i-k]
                xp = a[i-k]
                v1 = v if v > s else s
                i1 = xp
                while i1 <= m:
                    if v1 > b1[i1]: b1[i1] = v1
                    i1 += i1 & -i1
                v2 = p if p > s else s
                i2 = m - xp + 1
                while i2 <= m:
                    if v2 > b2[i2]: b2[i2] = v2
                    i2 += i2 & -i2
            x = a[i]
            r1, i1 = 0, x - 1
            while i1 > 0:
                if b1[i1] > r1: r1 = b1[i1]
                i1 -= i1 & -i1
            pi = x + r1
            r2, i2 = 0, m - x
            while i2 > 0:
                if b2[i2] > r2: r2 = b2[i2]
                i2 -= i2 & -i2
            vi = x + r2
            si = x
            dp.append((pi, vi, si))
            if pi > ans: ans = pi
            if vi > ans: ans = vi
            if si > ans: ans = si
        return ans