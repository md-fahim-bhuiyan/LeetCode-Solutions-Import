class Solution:
    def minNumberOfSemesters(self, n, relations, k):
        prereq = [0] * n
        for u, v in relations:
            prereq[v - 1] |= 1 << (u - 1)

        dp = [float('inf')] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == float('inf'):
                continue
            can = []
            for i in range(n):
                if not (mask >> i) & 1 and (prereq[i] & mask) == prereq[i]:
                    can.append(i)

            m = len(can)
            if m <= k:
                nxt = mask
                for i in can:
                    nxt |= 1 << i
                dp[nxt] = min(dp[nxt], dp[mask] + 1)
            else:
                sub = 0
                for i in range(k):
                    sub |= 1 << i
                limit = 1 << m
                while sub < limit:
                    if bin(sub).count('1') == k:
                        nxt = mask
                        for i in range(m):
                            if (sub >> i) & 1:
                                nxt |= 1 << can[i]
                        dp[nxt] = min(dp[nxt], dp[mask] + 1)
                    sub = (sub + 1) | (((sub ^ (sub + 1)) // 4) >> 1)

        return dp[(1 << n) - 1]
