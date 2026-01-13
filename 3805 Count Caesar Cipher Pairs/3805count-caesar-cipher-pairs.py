class Solution:
    def countPairs(self, words: List[str]) -> int:
        counts = Counter()
        for w in words:
            base = ord(w[0])
            key = tuple((ord(c) - base) % 26 for c in w)
            counts[key] += 1
        
        return sum(v * (v - 1) // 2 for v in counts.values())