class Solution:
  def numberOfGoodPartitions(self, nums: list[int]) -> int:
    MOD = 1_000_000_007
    ans = 1
    lastSeen = {}
    for i, num in enumerate(nums):
      lastSeen[num] = i
    maxRight = 0
    for i, num in enumerate(nums):
      if i > maxRight:
        ans = ans * 2 % MOD
      maxRight = max(maxRight, lastSeen[num])

    return ans