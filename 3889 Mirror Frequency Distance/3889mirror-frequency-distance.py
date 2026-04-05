class Solution:
    def mirrorFrequency(self, s: str) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
            
        ans = 0
        visited = set()
        
        for ch, val in freq.items():
            if ch.isalpha():
                mirror = chr(219 - ord(ch))
            else:
                mirror = chr(105 - ord(ch))
                
            pair = (ch, mirror) if ch < mirror else (mirror, ch)
            
            if pair not in visited:
                visited.add(pair)
                ans += abs(val - freq.get(mirror, 0))
                
        return ans