from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n

        # L[i]: non-decreasing length ending at i
        L = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                L[i] = L[i - 1] + 1

        # R[i]: non-decreasing length starting at i
        R = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        ans = max(max(L), max(R))  # zero replacement case

        for i in range(n):
            left = L[i - 1] if i > 0 else 0
            right = R[i + 1] if i + 1 < n else 0

            # Replace nums[i] to fit at least one side
            best = 1 + max(left, right)

            # Try to bridge both sides by choosing a value between neighbors
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                best = max(best, left + 1 + right)

            ans = max(ans, best)

        return ans