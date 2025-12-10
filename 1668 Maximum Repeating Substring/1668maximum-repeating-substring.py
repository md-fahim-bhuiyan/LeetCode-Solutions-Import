class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        if word not in sequence:
            return 0

        k = 1
        repeated = word
        while repeated in sequence:
            k += 1
            repeated += word
        return k - 1
