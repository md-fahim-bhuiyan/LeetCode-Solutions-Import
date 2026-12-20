
class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        n = len(nums)

        if k == 0:
            return 0

        if 2 * k > n:
            return -1

        # Optimization: already have enough peaks.
        peaks = sum(
            nums[i - 1] < nums[i] > nums[(i + 1) % n]
            for i in range(n)
        )

        if peaks >= k:
            return 0

        # Special case: maximum possible number of peaks.
        if 2 * k == n:

            def cost(i, p):
                if i % 2 == p:
                    diff = nums[(i + 1) % n] - nums[i]
                else:
                    diff = nums[i] - nums[(i + 1) % n]

                return max(diff + 1, 0)

            def calc(l, r, p):
                prev = curr = 0

                for i in range(l, r):
                    prev, curr = (
                        curr,
                        curr + max(cost(i, p) - (curr - prev), 0)
                    )

                return curr

            return min(
                max(
                    calc(0, n - 1, p),
                    calc(1, n - 2, p) + cost(n - 1, p)
                )
                for p in range(2)
            )

        # Precompute DP costs.
        dp = []

        for i in range(n):
            prev = curr = 0
            temp = [0]

            for j in range(k):
                x = (i + 2 * j + 1) % n

                for y in ((x - 1) % n, (x + 1) % n):
                    prev, curr = (
                        curr,
                        curr + max(
                            max(nums[y] + 1 - nums[x], 0)
                            - (curr - prev),
                            0
                        )
                    )

                temp.append(curr)

            dp.append(temp)

        ans = float('inf')

        # Combine precomputed DP segments.
        for i in range(min(n, 2 * k + 1)):
            dp2 = dp[i][:]

            for j in range(i + 1, i + n - 2 * k):
                for x in range(k, 0, -1):
                    for y in range(x):
                        dp2[x] = min(
                            dp2[x],
                            dp2[y] + dp[(j + 2 * y) % n][x - y]
                        )

            ans = min(ans, dp2[k])

        return ans
