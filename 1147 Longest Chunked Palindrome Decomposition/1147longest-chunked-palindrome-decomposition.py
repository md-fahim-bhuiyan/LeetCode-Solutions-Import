class Solution:
    def longestDecomposition(self, text: str) -> int:
        count = 0
        l = 0
        n = len(text)

        for r in range(1, n // 2 + 1):
            if text[l:r] == text[n - r:n - l]:
                count += 2
                l = r

        return count + (2 * l < n)
