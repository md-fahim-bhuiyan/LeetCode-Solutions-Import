import sys

class Solution:
    def subtreeInversionSum(self, edges: list[list[int]], nums: list[int], k: int) -> int:
        n = len(nums)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        order = []
        stack = [0]
        parent = [-1] * n
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    stack.append(v)
        order.reverse()

        dp0 = [[0] * (k + 1) for _ in range(n)]
        dp1 = [[0] * (k + 1) for _ in range(n)]

        for u in order:
            for d in range(k + 1):
                res0_no = nums[u]
                res1_no = -nums[u]
                
                next_d = min(k, d + 1)
                for v in adj[u]:
                    if v == parent[u]: continue
                    res0_no += dp0[v][next_d]
                    res1_no += dp1[v][next_d]
                
                if d >= k:
                    res0_flip = -nums[u]
                    res1_flip = nums[u]
                    for v in adj[u]:
                        if v == parent[u]: continue
                        res0_flip += dp1[v][1]
                        res1_flip += dp0[v][1]
                    
                    dp0[u][d] = max(res0_no, res0_flip)
                    dp1[u][d] = max(res1_no, res1_flip)
                else:
                    dp0[u][d] = res0_no
                    dp1[u][d] = res1_no

        return dp0[0][k]