class Solution:
    def longestCommonPrefix(self, words: List[str]) -> List[int]:
        n = len(words)
        if n < 2:
            return [0]*n
        l = [0]*(n-1)
        for i in range(n-1):
            a, b = words[i], words[i+1]
            m, j = min(len(a), len(b)), 0
            while j < m and a[j] == b[j]: j += 1
            l[i] = j
        pm = [0]*(n-1)
        pm[0] = l[0]
        for i in range(1, n-1): pm[i] = pm[i-1] if pm[i-1] > l[i] else l[i]
        sm = [0]*(n-1)
        sm[n-2] = l[n-2]
        for i in range(n-3, -1, -1): sm[i] = sm[i+1] if sm[i+1] > l[i] else l[i]

        res = [0]*n
        for i in range(n):
            left = pm[i-2] if i >= 2 else 0
            right = sm[i+1] if i+1 <= n-2 else 0
            mx = left if left > right else right
            if 0 < i < n-1:
                a, b = words[i-1], words[i+1]
                m = min(len(a), len(b))
                j = 0
                while j < m and a[j] == b[j]: j += 1
                t = j
                mx = mx if mx > t else t
            res[i] = mx
        return res