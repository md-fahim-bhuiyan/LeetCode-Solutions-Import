import sys
from itertools import accumulate

class Solution:
    def stoneGameV(self, stoneValue: list[int]) -> int:
        n = len(stoneValue)
        mem = [[-1] * n for _ in range(n)]
        prefix = [0] + list(accumulate(stoneValue))

        def dp(i: int, j: int) -> int:
            if i == j:
                return 0
            if mem[i][j] != -1:
                return mem[i][j]

            max_score = 0
            for p in range(i, j):
                leftSum = prefix[p + 1] - prefix[i]
                rightSum = prefix[j + 1] - prefix[p + 1]

                if leftSum < rightSum:
                    score = leftSum + dp(i, p)
                    max_score = max(max_score, score)
                elif leftSum > rightSum:
                    score = rightSum + dp(p + 1, j)
                    max_score = max(max_score, score)
                else:
                    score_left = rightSum + dp(p + 1, j)
                    score_right = leftSum + dp(i, p)
                    max_score = max(max_score, score_left, score_right)

            mem[i][j] = max_score
            return mem[i][j]

        return dp(0, n - 1)


if __name__ == "__main__":
    sol = Solution()
    print(sol.stoneGameV([6, 2, 3, 4, 55]))