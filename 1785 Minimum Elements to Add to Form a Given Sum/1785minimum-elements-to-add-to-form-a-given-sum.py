import math

class Solution:
    def minElements(self, nums, limit, goal):
        total_sum = sum(nums)
        diff = abs(goal - total_sum)
        return math.ceil(diff / limit)