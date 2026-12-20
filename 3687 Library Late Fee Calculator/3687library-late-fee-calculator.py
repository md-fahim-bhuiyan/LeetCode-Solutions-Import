class Solution:
    def lateFee(self, daysLate: List[int]) -> int:
        return sum(1 if i == 1 else i * 3 if i > 5 else i * 2 for i in daysLate)