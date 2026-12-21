class Solution:
    def maxNumberOfApples(self, weight: List[int]) -> int:

        weight.sort()

        cur_sum = 0

        for i, wt in enumerate(weight):

            cur_sum += wt

            if cur_sum > 5000:
                return i

        return i + 1