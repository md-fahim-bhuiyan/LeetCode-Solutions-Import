class Solution:
  def countOperationsToEmptyArray(self, nums: list[int]) -> int:
    n = len(nums)
    ans = n
    numToIndex = {}
    for i, num in enumerate(nums):
      numToIndex[num] = i
    nums.sort()
    for i in range(1, n):
      if numToIndex[nums[i]] < numToIndex[nums[i - 1]]:
        ans += n - i

    return ans