import bisect

class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        h = sorted(zip(costs, capacity))
        n = len(h)
        vals = [x[0] for x in h]
        mx = [0] * n
        cur = 0
        for i in range(n):
            cur = max(cur, h[i][1])
            mx[i] = cur
            
        ans = 0
        for i in range(n):
            w, c = h[i]
            if w >= budget:
                break
            if c > ans:
                ans = c
            
            rem = budget - w
            idx = bisect.bisect_left(vals, rem)
            lim = min(i, idx) - 1
            
            if lim >= 0:
                tot = c + mx[lim]
                if tot > ans:
                    ans = tot
                    
        return ans