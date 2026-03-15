from collections import defaultdict


class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:
        cnt = defaultdict(int)
        cnt1 = defaultdict(int)
        for num in nums1:
            cnt[num] += 1
            cnt1[num] += 1
        for num in nums2:
            cnt[num] += 1
        for v in cnt.values():
            if v % 2 == 1:
                return -1
        ans = 0
        for k, v in cnt.items():
            ans += abs(v // 2 - cnt1[k])
        return ans // 2
            