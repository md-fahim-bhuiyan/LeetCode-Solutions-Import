class Solution:
  def minIncrementOperations(self, nums: list[int], k: int) -> int:
    prev3 = 0
    prev2 = 0
    prev1 = 0
    for num in nums:
      dp = min(prev1, prev2, prev3) + max(0, k - num)
      prev3 = prev2
      prev2 = prev1
      prev1 = dp

    return min(prev1, prev2, prev3)