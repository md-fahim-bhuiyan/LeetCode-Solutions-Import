class Solution:
    def countArrangement(self, n: int) -> int:
        from functools import lru_cache

        @lru_cache(None)
        def dfs(num, mask):
            if num > n:
                return 1
            count = 0
            for i in range(1, n + 1):
                if not (mask & (1 << i)) and (num % i == 0 or i % num == 0):
                    count += dfs(num + 1, mask | (1 << i))
            return count

        return dfs(1, 0)
