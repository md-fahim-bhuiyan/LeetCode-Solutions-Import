class Solution:
  def maxAlternatingSum(self, nums: list[int]) -> int:
    even = 0
    odd = 0

    for num in nums:
      even = max(even, odd + num)
      odd = even - num

    return even