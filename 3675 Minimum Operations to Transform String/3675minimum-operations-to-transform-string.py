class Solution:
    def minOperations(self, s: str) -> int:
        res = 0
        for c in s:
            steps = (26 - (ord(c) - ord('a'))) % 26
            res = max(res, steps)
        return res
