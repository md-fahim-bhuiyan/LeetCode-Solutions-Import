class Solution:
    def almostPalindromic(self, s: str) -> int:
        n = len(s)
        
        if n < 2:
            return 0
            
        pal_2 = [True] * n
        almost_2 = [False] * n
        
        pal_1 = [False] * (n - 1)
        almost_1 = [True] * (n - 1)
        
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                pal_1[i] = True
                
        max_len = 2
        
        for length in range(3, n + 1):
            pal_0 = [False] * (n - length + 1)
            almost_0 = [False] * (n - length + 1)
            
            for i in range(n - length + 1):
                j = i + length - 1
                
                if s[i] == s[j]:
                    pal_0[i] = pal_2[i + 1]
                    
                if pal_0[i]:
                    almost_0[i] = True
                elif s[i] == s[j]:
                    almost_0[i] = almost_2[i + 1]
                else:
                    almost_0[i] = pal_1[i + 1] or pal_1[i]
                    
                if almost_0[i]:
                    max_len = length
                    
            pal_2 = pal_1
            pal_1 = pal_0
            almost_2 = almost_1
            almost_1 = almost_0
            
        return max_len