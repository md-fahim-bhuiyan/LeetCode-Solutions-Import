class Solution:
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        if value == 1:
            return -1
            
        p = value
        for i in range(2, math.isqrt(value) + 1):
            if value % i == 0:
                p = i
                break
                
        mb = (value - p) // 2
        
        if index > mb:
            return -1
            
        if index == n - 1:
            return value
            
        return value + p + 2 * (n - 1 - index - 1)