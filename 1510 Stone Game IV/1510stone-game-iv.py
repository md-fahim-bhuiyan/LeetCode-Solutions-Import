class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        # dp[i] := the winning result for n = i
        dp = [False] * (n + 1)

        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                if not dp[i - j * j]:  # Removing j^2 stones make the opponent lose.
                    dp[i] = True       # So, we win.
                    break
                j += 1

        return dp[n]