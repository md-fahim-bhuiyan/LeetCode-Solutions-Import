class Solution:
    def largestNumber(self, cost, target):
        dp = [float('-inf')] * (target + 1)
        dp[0] = 0

        for i in range(1, target + 1):
            for d in range(9):
                if i >= cost[d]:
                    dp[i] = max(dp[i], dp[i - cost[d]] + 1)

        if dp[target] < 0:
            return "0"

        ans = ""
        for d in range(8, -1, -1):
            while target >= cost[d] and dp[target] == dp[target - cost[d]] + 1:
                target -= cost[d]
                ans += str(d + 1)

        return ans
