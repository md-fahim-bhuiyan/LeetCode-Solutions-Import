class Solution:
    def selfDivisiblePermutationCount(self, n: int) -> int:
        # Calculate the permanent using DP and bitmasking
        dp = [0] * (1 << n)
        dp[0] = 1  # Base case

        # Iterate over all bitmasks
        shift_j = [(1 << i, i+1) for i in range(n)]
        for mask in range(1, 1 << n):
            bit_count = mask.bit_count()
            for shift, j in shift_j:
                if mask & shift and gcd(j, bit_count) == 1:
                    dp[mask] += dp[mask ^ shift]

        return dp[-1]
        return dp[s - 1]
        