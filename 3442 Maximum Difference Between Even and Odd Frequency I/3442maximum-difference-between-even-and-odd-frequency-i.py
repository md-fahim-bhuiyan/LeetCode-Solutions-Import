from collections import Counter

class Solution:
    def maxDifference(self, s: str) -> int:  # renamed to match driver
        freq = Counter(s)
        
        odd_freqs = [v for v in freq.values() if v % 2 == 1]
        even_freqs = [v for v in freq.values() if v % 2 == 0]
        
        return max(odd_freqs) - min(even_freqs)
