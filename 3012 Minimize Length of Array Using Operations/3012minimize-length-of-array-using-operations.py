class Solution:
  def minimumArrayLength(self, nums: list[int]) -> int:
    minNum = min(nums)
    if any(num % minNum > 0 for num in nums):
      return 1
    return (nums.count(minNum) + 1) // 2