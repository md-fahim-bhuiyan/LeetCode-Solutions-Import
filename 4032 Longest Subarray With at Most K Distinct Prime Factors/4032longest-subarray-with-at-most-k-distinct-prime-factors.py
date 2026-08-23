class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        max_val = max(nums)
        spf = list(range(max_val + 1))
        for i in range(2, int(max_val**0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, max_val + 1, i):
                    if spf[j] == j:
                        spf[j] = i
        
        def get_prime_factors(n):
            factors = []
            while n > 1:
                p = spf[n]
                factors.append(p)
                while n % p == 0:
                    n //= p
            return factors

        num_factors = [get_prime_factors(x) for x in nums]

        from collections import defaultdict
        p_counts = defaultdict(int)
        distinct_p_count = 0
        left = 0
        max_len = 0

        for right in range(len(nums)):
            for p in num_factors[right]:
                if p_counts[p] == 0:
                    distinct_p_count += 1
                p_counts[p] += 1
            
            while distinct_p_count > k:
                for p in num_factors[left]:
                    p_counts[p] -= 1
                    if p_counts[p] == 0:
                        distinct_p_count -= 1
                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len