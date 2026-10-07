class Solution:
    def minRotations(self, n: int, s: str) -> int:
        f = lambda a, b: min((a - b) % 10, (b - a) % 10)
        d = [0, *map(int, s)]
        return sum(map(f, d, d[1:])) + min(f(a, d[-1]) - f(a, b) for a, b in zip(d, d[1:]))