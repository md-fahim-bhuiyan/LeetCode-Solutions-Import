import heapq
from typing import List, Tuple

class Solution:
    def kthSmallest(self, mat: List[List[int]], k: int) -> int:
        row = mat[0]

        for i in range(1, len(mat)):
            row = self.kSmallestPairSums(row, mat[i], k)

        return row[k - 1]

    def kSmallestPairSums(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        ans = []
        minHeap: List[Tuple[int, int, int]] = []  # (sum, i, j)

        for i in range(min(k, len(nums1))):
            heapq.heappush(minHeap, (nums1[i] + nums2[0], i, 0))

        while minHeap and len(ans) < k:
            sum_, i, j = heapq.heappop(minHeap)
            ans.append(sum_)
            if j + 1 < len(nums2):
                heapq.heappush(minHeap, (nums1[i] + nums2[j + 1], i, j + 1))

        return ans