import heapq

class Solution(object):
    def sortArray(self, nums, pre, cost):
        n = len(nums)
        
        min_cost = {}
        for p, c in zip(pre, cost):
            if p > 1:
                if p not in min_cost or c < min_cost[p]:
                    min_cost[p] = c
                    
        m = max(min_cost.keys()) if min_cost else 0
        
        for i in range(m, n):
            if nums[i] != i:
                return -1
                
        start = tuple(nums[:m])
        target = tuple(range(m))
        if start == target:
            return 0
            
        ops = list(min_cost.items())
        
        dist_f = {start: 0}
        dist_b = {target: 0}
        pq_f = [(0, start)]
        pq_b = [(0, target)]
        
        ans = float('inf')
        
        while pq_f and pq_b:
            if pq_f[0][0] + pq_b[0][0] >= ans:
                break
                
            if len(pq_f) <= len(pq_b):
                d, u = heapq.heappop(pq_f)
                if d > dist_f.get(u, float('inf')):
                    continue
                for p, c in ops:
                    v = u[:p][::-1] + u[p:]
                    nd = d + c
                    if nd < dist_f.get(v, float('inf')):
                        dist_f[v] = nd
                        heapq.heappush(pq_f, (nd, v))
                        if v in dist_b:
                            ans = min(ans, nd + dist_b[v])
            else:
                d, u = heapq.heappop(pq_b)
                if d > dist_b.get(u, float('inf')):
                    continue
                for p, c in ops:
                    v = u[:p][::-1] + u[p:]
                    nd = d + c
                    if nd < dist_b.get(v, float('inf')):
                        dist_b[v] = nd
                        heapq.heappush(pq_b, (nd, v))
                        if v in dist_f:
                            ans = min(ans, nd + dist_f[v])
                            
        return ans if ans != float('inf') else -1