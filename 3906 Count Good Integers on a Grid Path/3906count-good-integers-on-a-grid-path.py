from functools import lru_cache
class Solution:
    def countGoodIntegersOnPath(self, l: int, r: int, directions: str) -> int:
        p_idx = [0]
        cr, cc = 0, 0
        for d in directions:
            if d == 'D':
                cr += 1
            else:
                cc += 1
            p_idx.append(cr * 4 + cc)
        p_set = set(p_idx)
        def solve(n):
            if n < 0:
                return 0
            s = str(n).zfill(16)
            @lru_cache(None)
            def dp(idx, last, is_less):
                if idx == 16:
                    return 1
                res = 0
                lim = int(s[idx]) if not is_less else 9
                
                if idx in p_set:
                    for d in range(last, lim + 1):
                        res += dp(idx + 1, d, is_less or (d < lim))
                else:
                    for d in range(lim + 1):
                        res += dp(idx + 1, last, is_less or (d < lim))
                return res
            ans = dp(0, 0, False)
            dp.cache_clear()
            return ans    
        return solve(r) - solve(l - 1)
        
        