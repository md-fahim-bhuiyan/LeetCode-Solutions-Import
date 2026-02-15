class Solution:
    def minOperations(self, k: int) -> int:
        x = math.ceil(math.sqrt(k))
        y = (k - 1) // x + 1 - 1  # ceil(k / x) - 1
        return x - 1 + y