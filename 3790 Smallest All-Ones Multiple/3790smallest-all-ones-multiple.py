class Solution:
    def minAllOneMultiple(self, k: int) -> int:
        seen = set()
        num = 0
        for d in range(1, k + 2):
            num = (num * 10 + 1) % k
            if num == 0:
                return d
            if num in seen:
                return -1
            seen.add(num)
        return -1