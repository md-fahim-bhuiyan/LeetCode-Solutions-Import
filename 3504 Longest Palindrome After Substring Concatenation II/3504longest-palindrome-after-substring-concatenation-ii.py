fmax = lambda x, y: x if x > y else y

class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        t = t[::-1]
        s = [ord(c) for c in s]
        t = [ord(c) for c in t]
        n = len(s)
        m = len(t)
        
        dp = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                if s[i] == t[j]:
                    dp[i][j] = dp[i + 1][j + 1] + 1
        
        def calc(x):
            k = len(x)
            res = [0] * (k + 1)
            
            for i in range(k):
                l = r = i
                res[l] = fmax(res[l], 1)
                while l > 0 and r + 1 < k and x[l - 1] == x[r + 1]:
                    l -= 1
                    r += 1
                    res[l] = fmax(res[l], r - l + 1)
            
            for i in range(1, k):
                if x[i - 1] == x[i]:
                    l = i - 1
                    r = i
                    res[l] = fmax(res[l], 2)
                    while l > 0 and r + 1 < k and x[l - 1] == x[r + 1]:
                        l -= 1
                        r += 1
                        res[l] = fmax(res[l], r - l + 1)
            return res
        
        ws = calc(s)
        wt = calc(t)
        res = fmax(max(ws), max(wt))
        for i in range(n):
            for j in range(m):
                res = fmax(res, dp[i][j] * 2 + fmax(ws[i + dp[i][j]], wt[j + dp[i][j]]))
        return res