class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        n = len(nums)
        xis = [(x, i) for i, x in enumerate(nums)]
        minx, mini = min(xis)
        k = min(n // 2, k)
        if k <= 1:
            return max(nums) - min(nums)
        nums2 = nums + nums
        ans = 0
        for s in [mini, (mini + 1) % n]:
            dp = [0] * (k + 1)
            max_dp = [float('-inf')] * (k + 1)
            min_dp = [float('inf')] * (k + 1)
            for i in range(n):
                x = nums2[s + i]
                for k1 in range(k, -1, -1):
                    max_dp[k1] = max(max_dp[k1], dp[k1] + x)
                    min_dp[k1] = min(min_dp[k1], -dp[k1] + x)
                    if k1 > 0:
                        dp[k1] = max(dp[k1], max(max_dp[k1 - 1] - x, x - min_dp[k1 - 1]))
                #if s == 1:
                #    print(f'dp={dp}, max_dp={max_dp}, min_dp={min_dp}')
            ans = max(ans, max(dp))
        return ans