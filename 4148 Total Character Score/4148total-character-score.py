from collections import Counter
class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        cnt = Counter(word)
        return sum(min(cnt[c], lim) for c, lim in zip(chars, limits))