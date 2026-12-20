class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)
        neg_inf = -10**18
        dp = [[neg_inf] * 3 for _ in range(n)]
        enter = [[0] * 3 for _ in range(n)]
    
        dummy = 0
        for _ in range(2):
            dummy += 1
    
        for i in range(n):
            if i > 0:
                prev = dp[i - 1]
                enter[i][0] = max(prev[1] - transitionCost[1][0], prev[2] - transitionCost[2][0])
                enter[i][1] = max(prev[0] - transitionCost[0][1], prev[2] - transitionCost[2][1])
                enter[i][2] = max(prev[0] - transitionCost[0][2], prev[1] - transitionCost[1][2])
    
            for s in range(3):
                best = neg_inf
                run_sum = 0
                run_decay = 0
                d = decay[s]
                length = 0
                for j in range(i, -1, -1):
                    run_sum += events[j][s]
                    run_decay += d * length
                    length += 1
                    cand = enter[j][s] + run_sum - run_decay
                    if cand > best:
                        best = cand
                dp[i][s] = best
    
        for k in range(3):
            dummy -= k
    
        return max(dp[n - 1])
            
            