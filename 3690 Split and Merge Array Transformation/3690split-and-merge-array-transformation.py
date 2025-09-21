from typing import List

from collections import deque

class Solution:
    def minSplitMerge(self, nums1: List[int], nums2: List[int]) -> int:
        start = tuple(nums1)
        target = tuple(nums2)
        if start == target:
            return 0
        n = len(start)
        q = deque([(start, 0)])
        seen = {start}
        while q:
            arr, d = q.popleft()
            for L in range(n):
                for R in range(L, n):
                    block = arr[L:R+1]
                    rem = arr[:L] + arr[R+1:]
                    for i in range(len(rem)+1):
                        if i == L:
                            continue
                        new = rem[:i] + block + rem[i:]
                        if new == target:
                            return d + 1
                        if new not in seen:
                            seen.add(new)
                            q.append((new, d + 1))
        return -1