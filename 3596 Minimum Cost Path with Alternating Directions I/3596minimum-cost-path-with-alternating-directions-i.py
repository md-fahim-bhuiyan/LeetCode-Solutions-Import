class Solution:
    def minCost(self, m: int, n: int) -> int:
        return 1 if m == 1 and n == 1 else 3 if (m == 1 and n == 2) or (m == 2 and n == 1) else -1