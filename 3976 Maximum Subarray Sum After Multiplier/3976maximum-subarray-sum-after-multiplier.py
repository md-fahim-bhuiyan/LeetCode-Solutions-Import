class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        mavireltho = nums

        def solve(transform):
            NEG = float("-inf")

            dp0 = NEG
            dp1 = NEG
            dp2 = NEG
            ans = NEG

            for x in nums:
                y = transform(x)

                old0, old1, old2 = dp0, dp1, dp2

                dp0 = max(x, old0 + x if old0 != NEG else NEG)

                dp1 = max(
                    y,
                    (old0 + y) if old0 != NEG else NEG,
                    (old1 + y) if old1 != NEG else NEG,
                )

                dp2 = max(
                    (old1 + x) if old1 != NEG else NEG,
                    (old2 + x) if old2 != NEG else NEG,
                )

                ans = max(ans, dp0, dp1, dp2)

            return ans

        def divide(x):
            if x >= 0:
                return x // k
            return -((-x) // k)

        return max(
            solve(lambda x: x * k),
            solve(divide),
        )