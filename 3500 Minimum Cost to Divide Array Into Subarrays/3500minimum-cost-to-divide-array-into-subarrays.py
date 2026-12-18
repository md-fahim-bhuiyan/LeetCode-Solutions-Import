class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        nums = list(accumulate(nums))
        cost = list(accumulate(cost)) + [0]
        base = [[0]*n for _ in range(n)]
        for l in range(n):
            for r in range(l, n):
                base[l][r] = nums[r] * (cost[r] - cost[l-1])
        @lru_cache(None)
        def dp(r: int) -> int:
            if r == n:
                return 0
            return k*(cost[-2] - cost[r-1]) + min(dp(rr+1) + base[r][rr] for rr in range(r, n))

        return dp(0)