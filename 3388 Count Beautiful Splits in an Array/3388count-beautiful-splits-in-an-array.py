class Solution:
  def beautifulSplits(self, nums: list[int]) -> int:
    n = len(nums)
    z = [self._zFunction(nums, start)
         for start in range(n)]
    return sum((j - i >= i + 1 and z[0][i + 1] >= i + 1)  # nums1 is a prefix of nums2
               or z[i + 1][j + 1] >= j - i  # nums2 is a suffix of nums3.
               for i in range(n - 2)
               for j in range(i + 1, n - 1))

  def _zFunction(self, nums: list[int], start: int) -> list[int]:
    n = len(nums)
    z = [0] * n
    l = start
    r = start
    for i in range(1 + start, n):
      if i < r:
        z[i] = min(r - i, z[i - l + start])
      while i + z[i] < n and nums[z[i] + start] == nums[i + z[i]]:
        z[i] += 1
      if i + z[i] > r:
        l = i
        r = i + z[i]
    return z