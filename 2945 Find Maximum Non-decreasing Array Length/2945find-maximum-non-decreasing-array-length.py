class Solution:
  def findMaximumLength(self, nums: list[int]) -> int:
    n = len(nums)
    prefix = list(itertools.accumulate(nums, initial=0))
    dp = [0] * (n + 1)
    bestLeft = [0] * (n + 2)

    for i in range(1, n + 1):
      bestLeft[i] = max(bestLeft[i], bestLeft[i - 1])
      l = bestLeft[i]
      r = bisect.bisect_left(prefix, 2 * prefix[i] - prefix[l])
      dp[i] = dp[l] + 1
      bestLeft[r] = i
    return dp[n]