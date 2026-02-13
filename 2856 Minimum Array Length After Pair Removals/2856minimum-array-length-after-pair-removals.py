class Solution:
  def minLengthAfterRemovals(self, nums: list[int]) -> int:
    n = len(nums)
    count = collections.Counter(nums)
    maxFreq = max(count.values())
    if maxFreq <= n / 2:
      return n % 2
    return maxFreq - (n - maxFreq)