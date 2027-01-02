class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        return sum(int(d) for s in map(str, nums) for d in s if s.count(d) >= 2)