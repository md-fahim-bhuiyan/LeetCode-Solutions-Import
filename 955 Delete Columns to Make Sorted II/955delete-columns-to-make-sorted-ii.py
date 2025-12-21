class Solution:
    def minDeletionSize(self, strs):
        n = len(strs)
        ans = 0
        sorted_pair = [False] * (n - 1)
        
        for j in range(len(strs[0])):
            for i in range(n - 1):
                if not sorted_pair[i] and strs[i][j] > strs[i + 1][j]:
                    ans += 1
                    break
            else:
                for i in range(n - 1):
                    sorted_pair[i] = sorted_pair[i] or strs[i][j] < strs[i + 1][j]
        
        return ans
