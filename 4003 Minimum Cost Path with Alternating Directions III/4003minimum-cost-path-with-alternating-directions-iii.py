import heapq

class Solution:
    def minCost(self, m: int, n: int, penalty: list[list[int]]) -> int:
        dist = {}
        pq = [(1, 0, 0, 1)]
        dist[(0, 0, 1)] = 1
        
        while pq:
            cost, r, c, k = heapq.heappop(pq)
            
            if r == m - 1 and c == n - 1:
                return cost
                
            p = k % 2
            if cost > dist.get((r, c, p), float('inf')):
                continue
                
            next_k = k + 1
            next_p = next_k % 2
            
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    is_allowed = (p == 1 and (dr, dc) in [(0, 1), (1, 0)]) or \
                                 (p == 0 and (dr, dc) in [(0, -1), (-1, 0)])
                    
                    entry_cost = (nr + 1) * (nc + 1)
                    extra = 0 if is_allowed else penalty[r][c]
                    new_cost = cost + entry_cost + extra
                    
                    if new_cost < dist.get((nr, nc, next_p), float('inf')):
                        dist[(nr, nc, next_p)] = new_cost
                        heapq.heappush(pq, (new_cost, nr, nc, next_k))
                        
            wait_extra = penalty[r][c]
            new_cost = cost + wait_extra
            if new_cost < dist.get((r, c, next_p), float('inf')):
                dist[(r, c, next_p)] = new_cost
                heapq.heappush(pq, (new_cost, r, c, next_k))

        return -1