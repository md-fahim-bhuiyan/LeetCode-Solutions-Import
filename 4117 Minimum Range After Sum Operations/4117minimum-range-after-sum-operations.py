class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        def rng(x, y, z):
            return max(x, y, z) - min(x, y, z)

        return min(
            rng(a, b, c),        # no operation
            rng(b + c, b, c),    # replace a
            rng(a, a + c, c),    # replace b
            rng(a, b, a + b),    # replace c
        )