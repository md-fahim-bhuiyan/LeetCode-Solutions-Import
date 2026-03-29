class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        mod = 1000000007
        
        if k > n - 1:
            return 0
        
        r = k
        if r > (n - 1) - r:
            r = (n - 1) - r
        
        top = 1
        bottom = 1
        start = (n - 1) - r + 1
        
        for x in range(start, n):
            top = (top * x) % mod
        
        for x in range(1, r + 1):
            bottom = (bottom * x) % mod
        
        ways = top * pow(bottom, mod - 2, mod)
        ways %= mod
        
        return (ways * 2) % mod