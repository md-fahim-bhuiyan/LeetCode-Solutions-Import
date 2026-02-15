class Solution:
    def prefixConnected(self, words: List[str], k: int) -> int:
        counts = {}
        for w in words:
            if len(w) >= k:
                p = w[:k]
                counts[p] = counts.get(p, 0) + 1
        
        res = 0
        for c in counts.values():
            if c >= 2:
                res += 1
                
        return res