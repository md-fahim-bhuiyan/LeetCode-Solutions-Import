class Solution:
    def minDeletions(self, s: str, q: List[List[int]]) -> List[int]:
        n = len(s)
        s = list(s)
        bit = [0] * (n + 1)

        def add(i, v):
            i += 1
            while i <= n:
                bit[i] += v
                i += i & -i

        def sum(i):
            i += 1
            r = 0
            while i > 0:
                r += bit[i]
                i -= i & -i
            return r

        for i in range(n - 1):
            if s[i] == s[i + 1]:
                add(i, 1)

        ans = []
        for x in q:
            if x[0] == 1:
                i = x[1]
                for j in (i - 1, i):
                    if 0 <= j < n - 1:
                        add(j, -1 if s[j] == s[j + 1] else 0)
                s[i] = 'A' if s[i] == 'B' else 'B'
                for j in (i - 1, i):
                    if 0 <= j < n - 1:
                        add(j, 1 if s[j] == s[j + 1] else 0)
            else:
                l, r = x[1], x[2]
                ans.append(0 if l == r else sum(r - 1) - sum(l - 1))
        return ans