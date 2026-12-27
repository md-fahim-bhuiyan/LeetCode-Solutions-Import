class Solution(object):
    def countSubarrays(self, nums):
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        ans = 0
        dp = {}

        for x in nums:
            new_dp = {(x, x): 1}
            for (a, g), cnt in dp.items():
                key = (a & x, gcd(g, x))
                new_dp[key] = new_dp.get(key, 0) + cnt

            dp = new_dp
            for (a, g), cnt in dp.items():
                if a == g:
                    ans += cnt
        return ans