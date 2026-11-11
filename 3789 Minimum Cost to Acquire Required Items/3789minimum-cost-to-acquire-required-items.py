class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        def calc(i: int) -> int:
            return i * costBoth + max(0, need1 - i) * cost1 + max(0, need2 - i) * cost2
        candidates = [
            0, 
            min(need1, need2), 
            max(need1, need2)
        ]
        return min(calc(i) for i in candidates)