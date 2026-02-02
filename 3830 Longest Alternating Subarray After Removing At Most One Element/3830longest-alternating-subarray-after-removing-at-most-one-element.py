class Solution:
    def longestAlternating(self, nums: List[int]) -> int:
        arr = nums
        siz = len(arr)
        lup = [1] * siz
        ldn = [1] * siz
        ans = 1

        for idx in range(1, siz):
            if arr[idx] > arr[idx - 1]:
                lup[idx] = ldn[idx - 1] + 1
            elif arr[idx] < arr[idx - 1]:
                ldn[idx] = lup[idx - 1] + 1
            ans = max(ans, lup[idx], ldn[idx])

        rup = [1] * siz
        rdn = [1] * siz
        for idx in range(siz - 2, -1, -1):
            if arr[idx] < arr[idx + 1]:
                rup[idx] = rdn[idx + 1] + 1
            elif arr[idx] > arr[idx + 1]:
                rdn[idx] = rup[idx + 1] + 1

        for idx in range(1, siz - 1):
            if arr[idx - 1] < arr[idx + 1]:
                ans = max(ans, ldn[idx - 1] + rdn[idx + 1])
            elif arr[idx - 1] > arr[idx + 1]:
                ans = max(ans, lup[idx - 1] + rup[idx + 1])
        
        return ans