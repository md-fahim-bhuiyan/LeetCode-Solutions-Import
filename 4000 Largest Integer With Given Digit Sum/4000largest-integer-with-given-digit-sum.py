class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        if s > 9 * n:
            return -1
        result = 0
        for _ in range(n):
            d = min(9, s)
            result = result * 10 + d
            s -= d 
        return result