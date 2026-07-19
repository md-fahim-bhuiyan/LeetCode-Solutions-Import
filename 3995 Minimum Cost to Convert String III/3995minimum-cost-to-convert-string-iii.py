class Solution(object):
    def minCost(self, source, target, rules, costs):
        n = len(source)
        if n != len(target):
            return -1
        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        for i in range(n):
            if dp[i] == INF:
                continue
            if source[i] == target[i]:
                dp[i + 1] = min(dp[i + 1], dp[i])
            for (pattern, replacement), cost in zip(rules, costs):
                length = len(pattern)
                if i + length > n:
                    continue
                if target[i:i + length] != replacement:
                    continue
                if all(p == '*' or p == source[i + j]
                       for j, p in enumerate(pattern)):
                    dp[i + length] = min(
                        dp[i + length],
                        dp[i] + cost + pattern.count('*')
                    )
        return -1 if dp[n] == INF else dp[n]