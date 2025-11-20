class Solution:
    def numOfSubsequences(self, s: str) -> int:
        n = len(s)
        prefixL, prefixLC = [0]*(n + 1), [0]*(n + 1)
        for i, ch in enumerate(s):
            prefixL[i + 1] = prefixL[i] + (ch == 'L')
            prefixLC[i + 1] = prefixLC[i] + (ch == 'C') * prefixL[i]
        suffixT, suffixCT = [0] * (n + 1), [0] * (n + 1)
        t, ct = 0, 0
        for i in range(n - 1, -1, -1):
            ch = s[i]
            if ch == 'T':
                t += 1
            elif ch == 'C':
                ct += t
            suffixT[i] = t
            suffixCT[i] = ct
        l, lc = 0, 0
        cnt = 0
        for ch in s:
            if ch == 'L':
                l += 1
            elif ch == 'C':
                lc += l
            elif ch == 'T':
                cnt += lc
        best = 0
        for p in range(n + 1):
            incL = suffixCT[p]
            incC = prefixL[p] * suffixT[p]
            incT = prefixLC[p]
            best = max(best, incL)
            best = max(best, incC)
            best = max(best, incT)
        
        return cnt + best