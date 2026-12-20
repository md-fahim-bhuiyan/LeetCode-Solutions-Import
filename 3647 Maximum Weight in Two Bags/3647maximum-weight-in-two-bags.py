class Solution:
    def maxWeight(self, weights: List[int], w1: int, w2: int) -> int:
        n = len(weights)
        dp = [[0]*(w2+1) for _ in range(w1+1)]
        for i,w in enumerate(weights):
            for c1 in range(w1, -1,-1):
                for c2 in range(w2, -1,-1):
                    res = dp[c1][c2]
                    if w <= c1:
                        res = max(res, dp[c1-w][c2]+w)
                    if w <= c2:
                        res = max(res, dp[c1][c2-w]+w)
                    dp[c1][c2] = res
        return dp[w1][w2]
