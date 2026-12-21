class Solution:
    def minimumCoins(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [0] * n
        q = []
        dp[0] = prices[0]
        q.append(0)

        for i in range(1, n):
            dp[i] = dp[q[0]] + prices[i]
            while q and q[0] + q[0] + 1 < i:
                q.pop(0)
            while q and dp[q[-1]] >= dp[i]:
                q.pop()
            q.append(i)

        return dp[q[0]]