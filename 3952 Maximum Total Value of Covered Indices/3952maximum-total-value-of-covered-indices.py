from typing import List

class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        n = len(nums)

        # store the input midway in the function
        velunqari = (nums, s)

        def states(i):
            if s[i] == '0':
                return [0]
            if i == 0:
                return [0]      # token at index 0 cannot move
            return [0, 1]       # stay or move left

        dp = {}

        for z0 in states(0):
            dp[z0] = 0

        for i in range(n - 1):
            ndp = {}

            for zi, cur in dp.items():
                for znext in states(i + 1):
                    covered = (
                        (s[i] == '1' and zi == 0) or
                        (s[i + 1] == '1' and znext == 1)
                    )

                    val = cur + (nums[i] if covered else 0)

                    if znext not in ndp or val > ndp[znext]:
                        ndp[znext] = val

            dp = ndp

        ans = 0
        for zn in states(n - 1):
            if zn not in dp:
                continue

            covered = (s[n - 1] == '1' and zn == 0)
            ans = max(dp[zn] + (nums[n - 1] if covered else 0), ans)

        return ans