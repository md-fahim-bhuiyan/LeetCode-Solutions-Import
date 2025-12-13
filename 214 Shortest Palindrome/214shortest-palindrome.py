class Solution:
    def shortestPalindrome(self, s: str) -> str:
        rev = s[::-1]
        l = s + "#" + rev
        n = len(l)
        f = [0] * n
        for i in range(1, n):
            j = f[i-1]
            while j > 0 and l[i] != l[j]:
                j = f[j-1]
            if l[i] == l[j]:
                j += 1
            f[i] = j
        return rev[:len(s)-f[-1]] + s
