class Solution:
    def countPermutations(self, c: List[int]) -> int:
        mod = 10**9+7
        n = len(c)
        for i in range(1, n):
            if c[i] <= c[0]:
                return 0
        res = 1
        for i in range(1, n):
            res = res * i % mod
        return res