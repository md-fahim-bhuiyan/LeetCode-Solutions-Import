class Solution:
    def largestEven(self, s: str) -> str:
        n = len(s)
        k = n - 1
        for i in range(n - 1, -1, -1):
            if s[i] == '1':
                k -= 1
            else:
                break
        return s[:k+1]