class Solution:
  def maxScore(self, nums: list[int]) -> int:
    return sum(itertools.accumulate(nums[:0:-1], max))