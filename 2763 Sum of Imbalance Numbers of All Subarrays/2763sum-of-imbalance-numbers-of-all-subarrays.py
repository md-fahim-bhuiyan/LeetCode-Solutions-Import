class Solution:
  def sumImbalanceNumbers(self, nums: list[int]) -> int:
    n = len(nums)
    left = [0] * n
    right = [0] * n

    numToIndex = [-1] * (n + 2)
    for i, num in enumerate(nums):
      left[i] = max(numToIndex[num], numToIndex[num + 1])
      numToIndex[num] = i

    numToIndex = [n] * (n + 2)
    for i in range(n - 1, -1, -1):
      right[i] = numToIndex[nums[i] + 1]
      numToIndex[nums[i]] = i

    return sum((i - left[i]) * (right[i] - i) for i in range(n)) - n * (n + 1) // 2