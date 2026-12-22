class Solution:
    def xorGame(self, nums: list[int]) -> bool:
        from functools import reduce
        from operator import xor
        total = reduce(xor, nums)
        return total == 0 or len(nums) % 2 == 0
