class Solution:
    def reverseByType(self, s: str) -> str:
        
        letters = [c for c in s if c.islower()]
        specials = [c for c in s if not c.islower()]
        letters.reverse()
        specials.reverse()
    
        l_idx = 0
        s_idx = 0
        res = []
        
        for char in s:
            if char.islower():
                res.append(letters[l_idx])
                l_idx += 1
            else:
                res.append(specials[s_idx])
                s_idx += 1
                
        return "".join(res)