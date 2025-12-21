class Solution:
    def minCost(self, s: str, cost: List[int]) -> int:
        n = len(s)
        d = {}
        t = 0
        for i in range(n):
            c = s[i]
            v = cost[i]
            t += v
            if c in d:
                d[c] += v
            else:
                d[c] = v
        
        m = 0
        for k in d:
            if d[k] > m:
                m = d[k]
                
        return t - m