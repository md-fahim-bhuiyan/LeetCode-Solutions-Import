import functools

class Solution:
    def twoEggDrop(self, n: int) -> int:
        @functools.lru_cache(None)
        def drop(k, n):
            if k == 1 or n <= 1:
                return n
            
            res = float('inf')
            l, r = 1, n
            while l <= r:
                mid = (l + r) // 2
                broken = drop(k - 1, mid - 1)
                unbroken = drop(k, n - mid)
                
                res = min(res, 1 + max(broken, unbroken))
                
                if broken >= unbroken:
                    r = mid - 1
                else:
                    l = mid + 1
            return res

        return drop(2, n)