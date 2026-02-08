from typing import List

class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        # nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff
        # nums1[i] - nums2[i] <= nums1[j] - nums2[j] + diff
        # Define arr[i] := nums1[i] - nums2[i] -> arr[i] <= arr[j] + diff
        arr = [nums1[i] - nums2[i] for i in range(len(nums1))]

        ans = 0
        def mergeSort(arr, l, r):
            nonlocal ans
            if l >= r:
                return

            m = (l + r) // 2
            mergeSort(arr, l, m)
            mergeSort(arr, m + 1, r)
            merge(arr, l, m, r)

        def merge(arr, l, m, r):
            nonlocal ans
            lo = m + 1
            hi = m + 1  # the first index s.t. arr[i] <= arr[hi] + diff

            # For each index i in the range [l, m], add `r - hi + 1` to `ans`.
            for i in range(l, m + 1):
                while hi <= r and arr[i] > arr[hi] + diff:
                    hi += 1
                ans += r - hi + 1

            sorted_arr = []
            i, j = l, m + 1

            while i <= m and j <= r:
                if arr[i] < arr[j]:
                    sorted_arr.append(arr[i])
                    i += 1
                else:
                    sorted_arr.append(arr[j])
                    j += 1

            while i <= m:
                sorted_arr.append(arr[i])
                i += 1

            while j <= r:
                sorted_arr.append(arr[j])
                j += 1

            arr[l:r+1] = sorted_arr

        mergeSort(arr, 0, len(arr) - 1)
        return ans