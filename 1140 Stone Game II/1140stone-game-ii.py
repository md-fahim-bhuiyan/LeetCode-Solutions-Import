from functools import lru_cache
from typing import List

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suffix = [0] * n
        suffix[-1] = piles[-1]
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]

        mem = [[-1] * n for _ in range(n)]

        def dp(i: int, M: int) -> int:
            if i + 2 * M >= n:
                return suffix[i]
            if mem[i][M] != -1:
                return mem[i][M]

            opponent = suffix[i]
            for X in range(1, 2 * M + 1):
                opponent = min(opponent, dp(i + X, max(M, X)))

            mem[i][M] = suffix[i] - opponent
            return mem[i][M]

        return dp(0, 1)