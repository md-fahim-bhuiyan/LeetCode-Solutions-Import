from typing import List

class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Result array
        ans = [0] * n

        # Prefix maximum array
        pre_max = [nums[0]] * n
        for i in range(1, n):
            pre_max[i] = max(pre_max[i - 1], nums[i])

        # Suffix minimum
        suf_min = float('inf')

        # Traverse from right to left
        for i in range(n - 1, -1, -1):

            if i + 1 < n:
                if pre_max[i] > suf_min:
                    ans[i] = ans[i + 1]
                else:
                    ans[i] = pre_max[i]
            else:
                if pre_max[i] <= suf_min:
                    ans[i] = pre_max[i]
                else:
                    ans[i] = 0

            # Update suffix minimum
            suf_min = min(suf_min, nums[i])

        return ans