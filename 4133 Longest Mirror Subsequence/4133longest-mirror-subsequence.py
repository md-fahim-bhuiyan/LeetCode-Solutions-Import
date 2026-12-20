class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        h = n//2
        off = h * 20

        L = [[0]* (h+1) for _ in range(n+1)]
        L[0][0] = 1 << off
        for i in range(n):
            x = nums[i]
            L[i + 1][0] = 1 << off
            lim = i + 1 if i + 1 < h else h
            for k in range(1, lim + 1):
                sh = L[i][k - 1] << x if x >= 0 else L[i][k - 1] >> (-x)
                L[i + 1][k] = L[i][k] | sh
                
        R = [[0] * (h + 1) for _ in range(n + 1)]
        R[n][0] = 1 << off
        for i in range(n - 1, -1, -1):
            x = nums[i]
            R[i][0] = 1 << off
            lim = n - i if n - i < h else h
            for k in range(1, lim + 1):
                sh = R[i + 1][k - 1] << x if x >= 0 else R[i + 1][k - 1] >> (-x)
                R[i][k] = R[i + 1][k] | sh
                
        for k in range(h, 0, -1):
            for m in range(k, n - k):
                if L[m][k] & R[m + 1][k]:
                    return 2 * k + 1
            for m in range(k, n - k + 1):
                if L[m][k] & R[m][k]:
                    return 2 * k
                    
        return 1