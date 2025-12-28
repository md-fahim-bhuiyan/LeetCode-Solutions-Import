import functools

class Solution:
    def countBalanced(self, low: int, high: int) -> int:
        def count_up_to(x: int) -> int:
            if x == 0:
                return 0
            s = str(x)
            L = len(s)
            S = [int(c) for c in s]
            
            @functools.lru_cache(None)
            def dp(pos: int, tight: int, started: int, actual: int, diff: int) -> int:
                if pos == L:
                    return 1 if started == 1 and actual >= 2 and diff == 0 else 0
                ans = 0
                up = S[pos] if tight == 1 else 9
                for d in range(up + 1):
                    new_tight = 1 if tight == 1 and d == up else 0
                    if started == 0 and d == 0:
                        new_started = 0
                        new_actual = 0
                        new_diff = diff
                    else:
                        new_started = 1
                        new_actual = actual + 1 if started == 1 else 1
                        p = new_actual
                        delta = d if p % 2 == 1 else -d
                        new_diff = diff + delta
                    ans += dp(pos + 1, new_tight, new_started, new_actual, new_diff)
                return ans
            
            return dp(0, 1, 0, 0, 0)
        
        return count_up_to(high) - count_up_to(low - 1)