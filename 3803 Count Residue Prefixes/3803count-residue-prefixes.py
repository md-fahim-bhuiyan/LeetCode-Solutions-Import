class Solution:
    def residuePrefixes(self, s: str) -> int:
        seen, d, ans = [0]*26, 0, 0
        for i, ch in enumerate(s, 1):
            j = ord(ch) - 97
            if not seen[j]: seen[j], d = 1, d + 1
            ans += (d == i % 3)
        return ans