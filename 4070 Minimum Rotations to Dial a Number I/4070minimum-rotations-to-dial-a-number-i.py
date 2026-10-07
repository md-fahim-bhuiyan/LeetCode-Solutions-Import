class Solution:
    def minRotations(self, s: str) -> int:
        return sum(min((int(b) - int(a)) % 10, (int(a) - int(b)) % 10) for a, b in zip('0' + s, s))