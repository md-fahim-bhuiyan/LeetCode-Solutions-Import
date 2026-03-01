class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        while True:
            merged = False
            n = len(s)
            for i in range(n):
                for j in range(i + 1, min(i + k + 1, n)):
                    if s[i] == s[j]:
                        s = s[:j] + s[j+1:]
                        merged = True
                        break
                if merged:
                    break
            if not merged:
                break
        return s