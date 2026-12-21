class Solution:
  def evenProduct(self, nums: list[int]) -> int:
    ans = 0
    numsBeforeEven = 0  
    for i, num in enumerate(nums):
      if num % 2 == 0:
        numsBeforeEven = i + 1
      ans += numsBeforeEven

    return ans