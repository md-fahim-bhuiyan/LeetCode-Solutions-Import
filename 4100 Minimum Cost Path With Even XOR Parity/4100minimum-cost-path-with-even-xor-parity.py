class Solution:
    def minActivationCost(self, edges: list[list[int]], values: list[int]) -> int:
        n = len(values)
        p = [v.bit_count() % 2 for v in values]
        ans = float('inf')
        adj = [[] for _ in range(n)]
        
        for u, v, c in edges:
            if p[u] == p[v]:
                if c < ans:
                    ans = c
            adj[u].append((v, c))
            adj[v].append((u, c))
            
        for i in range(n):
            if p[i] == 0:
                m1 = float('inf')
                m2 = float('inf')
                for v, c in adj[i]:
                    if p[v] == 1:
                        if c < m1:
                            m2 = m1
                            m1 = c
                        elif c < m2:
                            m2 = c
                if m2 != float('inf'):
                    if m1 + m2 < ans:
                        ans = m1 + m2
                        
        return ans if ans != float('inf') else -1