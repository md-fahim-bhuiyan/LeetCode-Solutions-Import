class Solution:
    def tallestBillboard(self, rods):
        dp = {0: 0}  # diff -> max shorter height

        for r in rods:
            cur = dp.copy()
            for diff, short in cur.items():
                # put on taller side
                dp[diff + r] = max(dp.get(diff + r, 0), short)

                # put on shorter side
                new_diff = abs(diff - r)
                dp[new_diff] = max(dp.get(new_diff, 0), short + min(diff, r))

        return dp.get(0, 0)
