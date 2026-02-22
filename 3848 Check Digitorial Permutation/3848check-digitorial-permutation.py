class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:

        digitorials = [1, 2, 145, 40585]
        
        s = str(n)
        sorted_digits = sorted(s)
        
        for num in digitorials:
            candidate = str(num)
            

            if len(candidate) != len(s):
                continue
            
            if sorted(candidate) == sorted_digits:
                return True
        
        return False
        