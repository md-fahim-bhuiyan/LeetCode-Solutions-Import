class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        ans = 0

        cnt = {'a':0,'b':0,'c':0}
        seen = {(0,0):-1}
        ca=cb=cc=0
        for i,ch in enumerate(s):
            if ch=='a': ca+=1
            elif ch=='b': cb+=1
            else: cc+=1
            key = (ca-cb, ca-cc)
            if key in seen:
                ans = max(ans, i - seen[key])
            else:
                seen[key] = i

        def best_pair(x, y, block):
            diff = 0
            first = {0:-1}
            res = 0
            for i,ch in enumerate(s):
                if ch == block:
                    diff = 0
                    first = {0:i}
                    continue
                if ch == x:
                    diff += 1
                elif ch == y:
                    diff -= 1
                if diff in first:
                    res = max(res, i - first[diff])
                else:
                    first[diff] = i
            return res

        ans = max(ans,
                  best_pair('a','b','c'),
                  best_pair('a','c','b'),
                  best_pair('b','c','a'))

        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            ans = max(ans, j - i)
            i = j
        return ans
