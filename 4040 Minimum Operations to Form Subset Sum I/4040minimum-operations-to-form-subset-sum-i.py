class Solution:
    def minOperations(self, nums: list[int], target_sum: int) -> int:
        item_costs = []
        for x in nums:
            costs = {}
            for m in range(14):
                val = x * (1 << m)
                
                d = 0
                curr = val
                while True:
                    if curr <= target_sum:
                        c = m + d
                        if curr not in costs or c < costs[curr]:
                            costs[curr] = c
                    if curr == 0:
                        break
                    curr //= 2
                    d += 1
                    
            item_costs.append(costs)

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