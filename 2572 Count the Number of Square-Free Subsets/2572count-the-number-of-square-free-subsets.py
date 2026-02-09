class Solution:
    def squareFreeSubsets(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        
        # Precompute masks for numbers 1-30
        num_to_mask = {}
        for i in range(2, 31):
            mask = 0
            is_square_free = True
            temp = i
            for idx, p in enumerate(primes):
                count = 0
                while temp % p == 0:
                    count += 1
                    temp //= p
                if count > 1:
                    is_square_free = False
                    break
                if count == 1:
                    mask |= (1 << idx)
            if is_square_free:
                num_to_mask[i] = mask

        # dp[mask] = count of subsets with that prime usage
        dp = [0] * 1024
        dp[0] = 1 # Base case: empty set
        
        ones = 0
        for x in nums:
            if x == 1:
                ones += 1
                continue
            if x not in num_to_mask:
                continue
            
            mask_x = num_to_mask[x]
            # Iterate backwards to avoid using the same element twice in one subset
            for mask in range(1023, -1, -1):
                if (mask & mask_x) == 0:
                    dp[mask | mask_x] = (dp[mask | mask_x] + dp[mask]) % MOD
        
        # Multiply by 2^ones to account for all subsets of '1's
        total = (sum(dp) * pow(2, ones, MOD)) % MOD
        
        # Subtract 1 to exclude the completely empty subset
        return (total - 1 + MOD) % MOD