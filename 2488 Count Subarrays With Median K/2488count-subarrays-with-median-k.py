from typing import List
from collections import defaultdict

class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        idx = nums.index(k)

        cnt = defaultdict(int)
        balance = 0
        cnt[0] = 1

        # Right side (including k)
        for i in range(idx + 1, len(nums)):
            if nums[i] > k:
                balance += 1
            else:
                balance -= 1
            cnt[balance] += 1

        ans = 0
        balance = 0

        # Left side (including k)
        for i in range(idx, -1, -1):
            if nums[i] > k:
                balance += 1
            elif nums[i] < k:
                balance -= 1

            ans += cnt[-balance] + cnt[1 - balance]

        return ans