from collections import deque

class Solution:
    def minOperations(self, nums: list[int], sum: int) -> int:
        target_sum = sum
        item_costs = []
        
        for x in nums:
            dist = {}
            q = deque([(x, 0)])
            dist[x] = 0
            
            while q:
                curr, d = q.popleft()
                
                # Option 1: Multiply by 2
                nxt1 = curr * 2
                if nxt1 <= target_sum and (nxt1 not in dist or d + 1 < dist[nxt1]):
                    dist[nxt1] = d + 1
                    q.append((nxt1, d + 1))
                
                # Option 2: Divide by 2 (floor)
                nxt2 = curr // 2
                if nxt2 not in dist or d + 1 < dist[nxt2]:
                    dist[nxt2] = d + 1
                    q.append((nxt2, d + 1))
            
            item_costs.append(dist)

        INF = float('inf')
        dp = [INF] * (target_sum + 1)
        dp[0] = 0

        for costs in item_costs:
            new_dp = list(dp)
            for v, cost in costs.items():
                if v == 0:
                    continue
                for s in range(target_sum, v - 1, -1):
                    if dp[s - v] != INF:
                        if dp[s - v] + cost < new_dp[s]:
                            new_dp[s] = dp[s - v] + cost
            dp = new_dp

        ans = dp[target_sum]
        return ans if ans != INF else -1