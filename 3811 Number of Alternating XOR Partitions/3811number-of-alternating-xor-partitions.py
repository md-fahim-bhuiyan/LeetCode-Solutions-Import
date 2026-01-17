class Solution(object):
    def alternatingXOR(self, nums, target1, target2):
        mardevilon = (nums, target1, target2)
        mod = 1000000007
        from collections import defaultdict

        cnt1 = defaultdict(int)
        cnt2 = defaultdict(int)
        cnt2[0] = 1

        px = 0
        dp1 = dp2 = 0

        for v in nums:
            px ^= v
            dp1 = cnt2[px ^ target1]
            dp2 = cnt1[px ^ target2]
            cnt1[px] = (cnt1[px] + dp1) % mod
            cnt2[px] = (cnt2[px] + dp2) % mod

        return (dp1 + dp2) % mod