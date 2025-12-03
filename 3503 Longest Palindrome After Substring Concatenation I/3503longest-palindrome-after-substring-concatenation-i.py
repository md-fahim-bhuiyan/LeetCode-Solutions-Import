class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        n = len(s)
        m = len(t)
        ans = 0
        for i in range(n + 1):
            for j in range(i + 1):
                for i1 in range(m + 1):
                    for j1 in range(i1 + 1):
                        v = s[j:i] + t[j1:i1]
                        if v == v[::-1] and len(v) > ans:
                            ans = len(v)
        return ans