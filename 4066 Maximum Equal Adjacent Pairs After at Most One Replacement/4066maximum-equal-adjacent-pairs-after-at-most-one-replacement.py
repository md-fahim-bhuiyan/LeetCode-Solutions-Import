class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        adjacent = list(zip(nums, nums[1:]))
        mixed = Counter((min(a, b), max(a, b)) for a, b in adjacent if a != b)
        return sum(a == b for a, b in adjacent) + max(mixed.values(), default=0)