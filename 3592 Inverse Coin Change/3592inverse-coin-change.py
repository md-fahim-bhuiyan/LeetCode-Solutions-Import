class Solution:
    def findCoins(self, w):
        n = len(w)
        dp = [1] + [0] * n
        res = []
        for i in range(1, n + 1):
            c = dp[i]
            d = w[i - 1]
            if c > d:
                return []
            if c < d:
                res.append(i)
                for j in range(i, n + 1):
                    dp[j] += dp[j - i]
        return res if dp[1:] == w else []