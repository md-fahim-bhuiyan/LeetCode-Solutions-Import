import collections

class Solution:
    def sortVowels(self, s: str) -> str:
        v_set = set("aeiou")
        cnt = collections.Counter(s)
        fst = {}
        
        for i, c in enumerate(s):
            if c in v_set and c not in fst:
                fst[c] = i
        
        idx = [i for i, c in enumerate(s) if c in v_set]
        v_ls = [s[i] for i in idx]
        
        v_ls.sort(key=lambda x: (-cnt[x], fst[x]))
        
        res = list(s)
        for i, c in zip(idx, v_ls):
            res[i] = c
            
        return "".join(res)