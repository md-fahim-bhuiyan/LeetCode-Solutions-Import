class Solution:
  def countQuadruplets(self, nums: list[int]) -> int:
    ans = 0
    dp = [0] * len(nums)
    for k in range(2, len(nums)):
      numLessThanK = 0
      for j in range(k):
        if nums[j] < nums[k]:
          numLessThanK += 1 
          ans += dp[j]
        elif nums[j] > nums[k]:
          dp[j] += numLessThanK

    return ans