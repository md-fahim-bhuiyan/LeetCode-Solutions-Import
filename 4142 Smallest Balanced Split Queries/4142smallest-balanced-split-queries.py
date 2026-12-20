class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n = len(s)

        first = [-1] * 26
        last = [-1] * 26
        for c in range(26):
            ch = chr(97 + c)
            p = s.find(ch)
            if p != -1:
                first[c] = p
                last[c] = s.rfind(ch)
                
        memo = {}
        ans = []
        
        for q in queries:
            if q in memo:
                ans.append(memo[q])
                continue
                
            c1 = ord(q[0]) - 97
            c2 = ord(q[1]) - 97
            
            fl = [(first[c], last[c]) for c in range(c1, c2 + 1) if first[c] != -1]
            if not fl:
                memo[q] = 0
                ans.append(0)
                continue
                
            lo, hi = 0, n - 2
            while lo < hi:
                mid = (lo + hi) >> 1
                diff = 0
                for f, l in fl:
                    if f <= mid:
                        diff += 1
                    if l > mid:
                        diff -= 1
                if diff >= 0:
                    hi = mid
                else:
                    lo = mid + 1
                    
            diff = 0
            for f, l in fl:
                if f <= lo:
                    diff += 1
                if l > lo:
                    diff -= 1
                    
            res = lo if diff == 0 else -1
            memo[q] = res
            ans.append(res)
            
        return ans
        