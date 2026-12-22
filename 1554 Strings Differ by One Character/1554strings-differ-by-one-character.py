class Solution:
    def differByOne(self, dict: List[str]) -> bool:
        MOD = 1e9 + 7
        hs = []
        
        for word in dict: 
            val = 0
            for ch in word:
                val = (26*val + ord(ch) - 97) % MOD
            hs.append(val)
        
        mult = 1
        
        for j in reversed(range(len(dict[0]))): 
            seen = {}
            
            for i, w in enumerate(dict): 
                val = (hs[i] - (ord(w[j]) - 97) * mult) % MOD
                
                if val in seen: 
                    
                    for ww in seen[val]: 
                        
                        if sum(x != xx for x, xx in zip(w, ww)) == 1:
                            return True 
                
                seen.setdefault(val, []).append(w)
            
            mult = 26 * mult % MOD
        
        return False