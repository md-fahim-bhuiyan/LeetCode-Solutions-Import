class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)
            
        order = [0]
        for u in order:
            order.extend(children[u])
            
        dp = score[:]
        for u in reversed(order):
            if children[u]:
                total = 0
                mn = float('inf')
                for v in children[u]:
                    val = dp[v]
                    total += val
                    if val < mn:
                        mn = val
                if op[u] == 1:
                    dp[u] += total - mn
                else:
                    dp[u] += total - min(0, mn)
                    
        return dp[0]