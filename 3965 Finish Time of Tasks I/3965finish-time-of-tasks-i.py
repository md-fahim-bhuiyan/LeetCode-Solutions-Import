import sys
sys.setrecursionlimit(200000)

class Solution:
    def finishTime(self, n: int, edges: List[List[int]], baseTime: List[int]) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            
        def f(i):
            if not g[i]:
                return baseTime[i]
            e, l = float('inf'), -1
            for v in g[i]:
                t = f(v)
                if t < e: e = t
                if t > l: l = t
            return 2 * l - e + baseTime[i]
            
        return f(0)