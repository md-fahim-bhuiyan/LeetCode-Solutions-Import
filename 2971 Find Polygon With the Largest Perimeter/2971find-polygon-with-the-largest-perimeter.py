class Solution:
  def largestPerimeter(self, nums: list[int]) -> int:
    prefix = sum(nums)
    for num in sorted(nums, reverse=True):
      prefix -= num
      if prefix > num:
        return prefix + num
    return -1