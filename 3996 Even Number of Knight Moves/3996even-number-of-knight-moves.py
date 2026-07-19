class Solution:
    def canReach(self, start: list[int], target: list[int]) -> bool:
        first_sum = start[0] + start[1]
        second_sum = target[0] + target[1]
        return first_sum % 2 == second_sum % 2