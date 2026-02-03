from typing import List

class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        n = len(nums)
        inc = [False] * n
        inc[0] = True
        for i in range(1, n):
            if nums[i-1] < nums[i] and inc[i-1]:
                inc[i] = True
            else:
                inc[i] = False
        inc2 = [False] * n
        inc2[-1] = True
        for i in range(n-2, -1, -1):
            if nums[i] < nums[i+1] and inc2[i+1]:
                inc2[i] = True
            else:
                inc2[i] = False
        dec_end = [i for i in range(n)]
        for i in range(n):
            j = i
            while j+1 < n and nums[j] > nums[j+1]:
                j += 1
            dec_end[i] = j
        for p in range(1, n-2):
            if not inc[p]:
                continue
            max_q = min(dec_end[p], n-2)
            for q in range(p+1, max_q+1):
                if inc2[q]:
                    return True
        return False
