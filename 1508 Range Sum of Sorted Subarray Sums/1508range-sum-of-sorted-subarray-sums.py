from typing import List, Tuple

class Solution:
    def rangeSum(self, nums: List[int], n: int, left: int, right: int) -> int:
        kMod = 1_000_000_007

        def subarraysAndSumNoGreaterThan(m: int) -> Tuple[int, int]:
            count = 0   # the number of subarrays <= m
            total = 0   # sum(subarrays)
            sum_ = 0    # the current sum
            window = 0  # the window sum
            i = 0

            for j in range(n):
                sum_ += nums[j] * (j - i + 1)
                window += nums[j]  # Extend each subarray that ends in j.
                while window > m:
                    sum_ -= window
                    window -= nums[i]  # Shrink the window.
                    i += 1
                count += j - i + 1
                total += sum_

            return count, total

        L = min(nums)
        R = sum(nums)

        def firstKSubarraysSum(k: int) -> int:
            l, r = L, R

            while l < r:
                m = l + (r - l) // 2
                if subarraysAndSumNoGreaterThan(m)[0] < k:
                    l = m + 1
                else:
                    r = m

            count, total = subarraysAndSumNoGreaterThan(l)
            # If count != k, there're subarray(s) have the same sum as l.
            return total - l * (count - k)

        return (firstKSubarraysSum(right) - firstKSubarraysSum(left - 1)) % kMod