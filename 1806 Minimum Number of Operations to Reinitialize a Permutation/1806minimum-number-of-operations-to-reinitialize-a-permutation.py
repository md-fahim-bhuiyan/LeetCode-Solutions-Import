class Solution:
    def reinitializePermutation(self, n: int) -> int:
        ans = 0
        i = 1
        
        while True:
            if i < n // 2:
                i = i * 2
            else:
                i = (i - n // 2) * 2 + 1
            ans += 1
            
            if i == 1:
                break
                
        return ans