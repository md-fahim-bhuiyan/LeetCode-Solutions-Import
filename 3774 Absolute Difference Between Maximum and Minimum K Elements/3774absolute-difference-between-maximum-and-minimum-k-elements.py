class Solution:
    def absDifference(self, a: List[int], k: int) -> int:
        a.sort()
        return abs(sum(a[-k:]) - sum(a[:k]))