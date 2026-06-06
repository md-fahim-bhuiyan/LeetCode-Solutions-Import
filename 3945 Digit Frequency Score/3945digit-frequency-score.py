from collections import Counter
class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        c = Counter(str(n))
        return sum(int(x) * int(c[x]) for x in c)