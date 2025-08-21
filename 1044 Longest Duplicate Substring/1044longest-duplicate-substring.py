class Solution:
    def longestDupSubstring(self, s: str) -> str:
        mod = 2**63-1
        n = len(s)
        a = 26

        def check(L):
            h = 0
            for i in range(L):
                h = (h*a + ord(s[i])) % mod
            seen = {h}
            aL = pow(a, L, mod)
            for start in range(1, n-L+1):
                h = (h*a - ord(s[start-1])*aL + ord(s[start+L-1])) % mod
                if h in seen:
                    return start
                seen.add(h)
            return -1

        left, right = 1, n
        start = 0
        while left <= right:
            mid = (left+right)//2
            pos = check(mid)
            if pos != -1:
                left = mid + 1
                start = pos
            else:
                right = mid - 1
        return s[start:start+right]
