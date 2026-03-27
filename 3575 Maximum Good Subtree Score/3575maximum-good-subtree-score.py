from typing import List

class Solution:
    def goodSubtreeSum(self, vals: List[int], par: List[int]) -> int:
        n = len(vals)
        MOD = 10**9 + 7

        def mask(x):
            m = 0
            while x > 0:
                d = x % 10
                if (m >> d) & 1:
                    return -1
                m |= 1 << d
                x //= 10
            return m

        tree = [[] for _ in range(n)]
        for i in range(1, n):
            tree[par[i]].append(i)

        val_mask = []
        for v in vals:
            val_mask.append(mask(v))

        def merge(dp, m, v):
            if m == -1:
                return
            items = list(dp.items())
            for s, val in items:
                if (s & m) == 0:
                    ns = s | m
                    dp[ns] = max(dp.get(ns, 0), val + v)

        def dfs(u):
            dp = {0: 0}
            for v in tree[u]:
                child = dfs(v)
                new_dp = dp.copy()
                for s1, v1 in dp.items():
                    for s2, v2 in child.items():
                        if (s1 & s2) == 0:
                            ns = s1 | s2
                            new_dp[ns] = max(new_dp.get(ns, 0), v1 + v2)
                dp = new_dp

            m = val_mask[u]
            if m != -1:
                items = list(dp.items())
                for s, v in items:
                    if (s & m) == 0:
                        ns = s | m
                        dp[ns] = max(dp.get(ns, 0), v + vals[u])

            return dp

        res = 0
        def dfs2(u):
            nonlocal res
            dp = {0: 0}
            for v in tree[u]:
                child = dfs2(v)
                new_dp = dp.copy()
                for s1, v1 in dp.items():
                    for s2, v2 in child.items():
                        if (s1 & s2) == 0:
                            ns = s1 | s2
                            new_dp[ns] = max(new_dp.get(ns, 0), v1 + v2)
                dp = new_dp

            m = val_mask[u]
            if m != -1:
                items = list(dp.items())
                for s, v in items:
                    if (s & m) == 0:
                        ns = s | m
                        dp[ns] = max(dp.get(ns, 0), v + vals[u])

            res = (res + max(dp.values())) % MOD
            return dp

        dfs2(0)
        return res