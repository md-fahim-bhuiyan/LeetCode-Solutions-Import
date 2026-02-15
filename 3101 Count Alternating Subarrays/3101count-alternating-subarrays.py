class Solution:
  def countAlternatingSubarrays(self, nums: list[int]) -> int:
    dp = [1] * len(nums)

    for i in range(1, len(nums)):
      if nums[i] != nums[i - 1]:
        dp[i] += dp[i - 1]

    return sum(dp)