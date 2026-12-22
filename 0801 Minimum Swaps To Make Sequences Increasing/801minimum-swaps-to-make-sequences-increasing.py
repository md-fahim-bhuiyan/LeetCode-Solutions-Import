class Solution:
    def minSwap(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        keep, swap = 0, 1
        for i in range(1, n):
            k, s = float('inf'), float('inf')
            if nums1[i] > nums1[i-1] and nums2[i] > nums2[i-1]:
                k = min(k, keep)
                s = min(s, swap + 1)
            if nums1[i] > nums2[i-1] and nums2[i] > nums1[i-1]:
                k = min(k, swap)
                s = min(s, keep + 1)
            keep, swap = k, s
        return min(keep, swap)
